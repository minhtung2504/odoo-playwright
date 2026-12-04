---
title: Yêu cầu quyền truy cập
linh_vuc: -
loai: chung_tu
model: document.user.access.request
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Yêu cầu quyền truy cập

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý yêu cầu quyền truy cập và mượn tài liệu.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp rồi chuyển sang Đã gửi sau đó duyệt hoặc từ chối hoặc hủy.
- [Trường và công thức chính](#công-thức-tính): Số lượng phiếu điều chuyển và số lượng quyền truy cập người dùng và danh sách tài liệu bổ sung.
- [Nút chính](#nút-bấm-và-chức-năng): Submit, Approve, Reject, Generate Lend, Generate Access, Xem yêu cầu quyền truy cập, Xem yêu cầu chuyển giao.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi nếu không chọn ít nhất một tùy chọn.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu quyền truy cập: Làm thế nào để xóa một yêu cầu quyền truy cập?
Cách hỏi khác: Cách xóa yêu cầu; Xóa yêu cầu quyền truy cập như thế nào?
Người dùng xóa chứng từ khi chứng từ ở trạng thái Nháp. Hệ thống báo lỗi "You can only delete a draft request !" nếu thực hiện ở trạng thái khác. Xem mục Xóa.

#### Yêu cầu quyền truy cập: Nút Submit có tác dụng gì?
Cách hỏi khác: Chức năng của nút Submit.
Hệ thống kiểm tra dữ liệu tài liệu và người phụ trách, kiểm tra thông tin nhân viên của người phụ trách và cập nhật trạng thái thành Đã gửi. Trạng thái đổi thành Đã gửi và không sinh chứng từ mới. Xem mục Submit.

#### Yêu cầu quyền truy cập: Tại sao hệ thống báo lỗi khi lưu thay đổi Cấp quyền truy cập hoặc Mượn tài liệu?
Cách hỏi khác: Lỗi "The request must choose at least one option" là gì?; Tại sao không lưu được yêu cầu?
Hệ thống yêu cầu chọn ít nhất một tùy chọn (quyền truy cập hoặc mượn). Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Yêu cầu quyền truy cập: Làm thế nào để duyệt một yêu cầu?
Cách hỏi khác: Cách phê duyệt yêu cầu; Duyệt yêu cầu như thế nào?
Nhấn nút Approve để phê duyệt yêu cầu. Hệ thống cập nhật trạng thái thành Đã duyệt. Xem mục Approve.

#### Yêu cầu quyền truy cập: Nút Generate Access thực hiện chức năng gì?
Cách hỏi khác: Chức năng của nút Generate Access.
Hệ thống mở giao diện cấp quyền với các thiết lập mặc định như Người yêu cầu là người dùng hiện tại và Tùy chọn chia sẻ lấy từ trường Tùy chọn chia sẻ của yêu cầu. Hệ thống hiển thị danh sách các yêu cầu cấp quyền có ID trùng với yêu cầu hiện tại. Xem mục Generate Access.

#### Yêu cầu quyền truy cập: Tính toán: Danh sách tài liệu bổ sung được xác định như thế nào?
Cách hỏi khác: Cách tính danh sách tài liệu bổ sung; Công thức danh sách tài liệu bổ sung
Danh sách tài liệu bổ sung được tính bằng cách lấy (Danh sách tài liệu trong Phiếu điều chuyển + Danh sách tài liệu trong Quyền truy cập người dùng) trừ đi Danh sách tài liệu hiện tại. Ví dụ:
- Danh sách tài liệu trong Phiếu điều chuyển: [Tài liệu A, Tài liệu B]
- Danh sách tài liệu trong Quyền truy cập người dùng: [Tài liệu B, Tài liệu C]
- Danh sách tài liệu hiện tại: [Tài liệu A]
- Kết quả: [Tài liệu B, Tài liệu C]
Xem mục Công thức tính.

#### Yêu cầu quyền truy cập: Tự điền: Trường Người yêu cầu lấy dữ liệu từ đâu?
Cách hỏi khác: Người yêu cầu tự động lấy từ đâu; Trường Người yêu cầu mặc định là gì
Trường Người yêu cầu mặc định được tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Yêu cầu quyền truy cập: Tự điền: Trường Ngày tạo yêu cầu có thể sửa được không?
Cách hỏi khác: Ngày tạo yêu cầu có cho phép chỉnh sửa không; Sửa trường Ngày tạo yêu cầu
Người dùng chỉ được phép chỉnh sửa trường Ngày tạo yêu cầu khi chứng từ ở trạng thái Nháp.
Xem mục Sửa và xóa theo trạng thái.

#### Yêu cầu quyền truy cập: Phân hệ khác: Hệ thống có tạo phiếu điều chuyển không?
Cách hỏi khác: Liên kết với phiếu điều chuyển; Tạo phiếu điều chuyển khi nào
Hệ thống tạo Phiếu điều chuyển khi thực hiện hành động liên kết.
Xem mục Liên kết phân hệ khác.

#### Yêu cầu quyền truy cập: Phân quyền: Ai có quyền xem và thao tác trên mọi bản ghi?
Cách hỏi khác: Ai có quyền quản trị tài liệu; Quyền của nhóm quản trị tài liệu
Người dùng thuộc nhóm quản trị tài liệu có quyền xem và thao tác trên mọi bản ghi.
Xem mục Phân quyền.

#### Yêu cầu quyền truy cập: Phân quyền: Người dùng cơ bản có quyền gì?
Cách hỏi khác: Quyền của người dùng cơ bản; Người dùng cơ bản được làm gì
Vai trò người dùng cơ bản có quyền Đọc, Ghi, Tạo, Xóa trên yêu cầu truy cập tài liệu. Tuy nhiên, người dùng cơ bản chỉ có quyền Đọc trên các bản ghi thuộc quyền quản lý hoặc liên quan đến bản thân.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Documents ‣ Request ‣ Make Request hoặc Documents ‣ Request ‣ Request In Process.

Các danh mục cần khai báo trước:
*   Người yêu cầu
*   Người hỗ trợ

Các tham số cần bật: không có.

Cách cấp số chứng từ: Hệ thống tự động cấp số theo quy tắc tùy chỉnh với tiền tố là DUAR và độ dài 5 ký tự.

### Yêu cầu quyền truy cập

Trường bắt buộc:
*   Tài liệu

Danh mục lựa chọn:
*   Người yêu cầu
*   Người hỗ trợ

## Quy trình

Nháp -> Đã gửi -> Đã duyệt / Từ chối / Hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã gửi | Submit | - | - |
| Đã gửi | Đã duyệt | Approve | - | - |
| Đã gửi | Từ chối | Reject | - | - |
| Đã gửi | Hủy | - | - | - |

Các bước chính của chức năng:
1. Tạo yêu cầu quyền truy cập mới với trạng thái Nháp.
2. Nhấn nút Submit để chuyển sang trạng thái Đã gửi.
3. Người quản lý thực hiện duyệt hoặc từ chối yêu cầu.
4. Nhấn nút Generate Access để cấp quyền truy cập khi yêu cầu ở trạng thái Đã duyệt.
5. Nhấn nút Generate Lend để mượn tài liệu khi yêu cầu ở trạng thái Đã duyệt.
6. Xem danh sách yêu cầu mượn tài liệu qua nút xem yêu cầu mượn tài liệu.
7. Xem danh sách yêu cầu cấp quyền truy cập qua nút xem yêu cầu cấp quyền truy cập.

> **Lưu ý:** Các nút Generate Lend và Generate Access chỉ khả dụng khi trạng thái là Đã duyệt.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới yêu cầu quyền truy cập
1. Truy cập menu Make Request.
2. Nhấn nút Generate Access.
3. Nhập thông tin vào trường Tài liệu.
4. Hệ thống cấp số tự động cho chứng từ với tiền tố DUAR.
5. Nhấn nút Submit để chuyển trạng thái từ Nháp sang trạng thái tiếp theo.

### Duyệt yêu cầu
1. Truy cập menu Request In Process.
2. Nhấn nút Approve để phê duyệt yêu cầu.

### Từ chối yêu cầu
1. Truy cập menu Request In Process.
2. Nhấn nút Reject để từ chối yêu cầu.

### Xem yêu cầu mượn tài liệu
1. Truy cập menu Request In Process.
2. Nhấn nút Xem yêu cầu mượn tài liệu để xem danh sách yêu cầu mượn tài liệu.

### Xem yêu cầu cấp quyền truy cập
1. Truy cập menu Request In Process.
2. Nhấn nút Xem yêu cầu cấp quyền truy cập để xem danh sách yêu cầu cấp quyền truy cập.

> **Lưu ý:** Nút **Generate Lend** chỉ hiển thị khi hệ thống không có quyền cấp hoặc không có mượn tài liệu hoặc trạng thái khác **Đã duyệt**.

## Kịch bản minh họa

Người dùng tạo yêu cầu quyền truy cập mới với trạng thái Nháp. Hệ thống yêu cầu chọn ít nhất một tài liệu hoặc người phụ trách.

Người dùng chọn tài liệu và người phụ trách, sau đó nhấn nút Submit. Hệ thống kiểm tra dữ liệu tài liệu, người phụ trách và thông tin nhân viên của người phụ trách. Trạng thái chuyển sang Đã gửi. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Người quản lý xem yêu cầu và nhấn nút Approve để chuyển sang trạng thái Đã duyệt.

Người quản lý nhấn nút Generate Access để cấp quyền truy cập. Hệ thống tạo Quyền truy cập của người dùng tài liệu khi thực hiện hành động liên kết.

Số liệu minh họa:
- Số lượng quyền truy cập người dùng: 5
- Danh sách tài liệu bổ sung: [Tài liệu B, TàiSúc C] (với Danh sách tài liệu trong Phiếu điều chuyển là [Tài liệu A, Tài liệu B], Danh sách tài liệu trong Quyền truy cập người dùng là [Tài liệu B, Tài liệu C] và Danh sách tài liệu hiện tại là [Tài liệu A])

### Kịch bản mượn tài liệu

Người dùng tạo yêu cầu quyền truy cập mới với trạng thái Nháp. Người dùng chọn tài liệu và người phụ trách, sau đó nhấn nút Submit. Hệ thống kiểm tra dữ liệu và cập nhật trạng thái thành Đã gửi.

Người quản lý duyệt yêu cầu và chuyển sang trạng thái Đã duyệt.

Người quản lý nhấn nút Generate Lend để mượn tài liệu. Hệ thống tạo Phiếu điều chuyển khi thực hiện hành động liên kết.

Số liệu minh họa:
- Số lượng phiếu điều chuyển: 3
- Danh sách tài liệu bổ sung: [Tài liệu B, Tài liệu C] (với Danh sách tài liệu trong Phiếu điều chuyển là [Tài liệu A, Tài liệu B], Danh sách tài liệu trong Quyền truy cập người dùng là [Tài liệu B, Tài liệu C] và Danh sách tài liệu hiện tại là [Tài liệu A])

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (18 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã | Code | Mã định danh cho tài liệu. | Tùy chỉnh Xboss |
| Tài liệu | Documents | Danh sách tài liệu liên quan. | Tùy chỉnh Xboss |
| Tài liệu bổ sung | Extra Documents | Danh sách tài liệu bổ sung. | Tùy chỉnh Xboss |
| Người yêu cầu | Requester | Người gửi yêu cầu. | Tùy chỉnh Xboss |
| Người hổ trợ | Supporter | Người hỗ trợ yêu cầu. | Tùy chỉnh Xboss |
| Người phụ trách nội dung | People in charge | Danh sách người phụ trách nội dung. | Tùy chỉnh Xboss |
| Ngày tạo yêu cầu | Request Date | Ngày gửi yêu cầu. | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái hiện tại của yêu cầu. | Tùy chỉnh Xboss |
| Mô tả | Description | Nội dung mô tả yêu cầu. | Tùy chỉnh Xboss |
| Phiếu điều chuyển | Transfers | Danh sách phiếu điều chuyển. | Tùy chỉnh Xboss |
| Phiếu mượn | Document Transfer Count | Số lượng phiếu mượn. | Tùy chỉnh Xboss |
| Quyền truy cập | Users Access | Danh sách quyền truy cập. | Tùy chỉnh Xboss |
| Cấp quyền truy cập | Document User Access Count | Số lượng cấp quyền truy cập. | Tùy chỉnh Xboss |
| Cấp quyền truy cập | Need Access | Xác định nhu cầu cấp quyền. | Tùy chỉnh Xboss |
| Mượn tài liệu | Need Transfer | Xác định nhu cầu mượn tài liệu. | Tùy chỉnh Xboss |
| Có thể cấp quyền | Can Adjust Access | Xác định quyền điều chỉnh quyền truy cập. | Tùy chỉnh Xboss |
| Miền lọc để yêu cầu tài liệu | Document Request Domain | Cấu hình miền lọc yêu cầu tài liệu. | Tùy chỉnh Xboss |
| Cho phép ở mức | Share as | Cấu hình mức độ chia sẻ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã | Hệ thống điền | gán thêm khi lưu mới | - | Không sửa tay |
| Tài liệu | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Tài liệu bổ sung | Tự tính | tự tính từ Tài liệu (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Người yêu cầu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Nháp |
| Người hổ trợ | Người dùng nhập | - | - | Luôn sửa được |
| Người phụ trách nội dung | Người dùng nhập | điền khi đổi Tài liệu | - | Khóa khi Trạng thái khác Nháp |
| Ngày tạo yêu cầu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái khác Nháp |
| Trạng thái | Người dùng nhập | mặc định Nháp | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu điều chuyển | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu mượn | Tự tính | tự tính từ Phiếu điều chuyển (có lưu) | - | Luôn sửa được |
| Quyền truy cập | Người dùng nhập | - | - | Luôn sửa được |
| Cấp quyền truy cập | Tự tính | tự tính từ Quyền truy cập (có lưu) | - | Luôn sửa được |
| Cấp quyền truy cập | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Mượn tài liệu | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi Trạng thái khác Nháp |
| Có thể cấp quyền | Tự tính | tự tính từ Người phụ trách nội dung | - | Luôn sửa được |
| Miền lọc để yêu cầu tài liệu | Tự tính | tự tính từ Người phụ trách nội dung, Mượn tài liệu | - | Luôn sửa được |
| Cho phép ở mức | Người dùng nhập | mặc định Chỉnh sửa | - | Khóa khi Trạng thái khác Nháp |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang được soạn thảo |
| Đã gửi | Chứng từ đã được gửi đi |
| Đã duyệt | Chứng từ đã được phê duyệt |
| Từ chối | Chứng từ bị từ chối |
| Hủy | Chứng từ bị hủy bỏ |

Giá trị của Cho phép ở mức:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chỉ xem | - |
| Chỉnh sửa | - |

## Giá trị tự động điền

Lúc tạo mới:
- Người yêu cầu: mặc định tính lúc tạo mới [Code]
- Ngày tạo yêu cầu: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Nháp
- Cho phép ở mức: mặc định Chỉnh sửa
- Mượn tài liệu: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Tài liệu: hệ thống điền Người phụ trách nội dung

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mã (gán thêm khi lưu mới), Tài liệu bổ sung, Phiếu mượn, Cấp quyền truy cập

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi luôn | - | Tùy chỉnh Xboss | có |
| Reject | ẩn khi luôn | - | Tùy chỉnh Xboss | có |
| Generate Lend | ẩn khi không Có thể cấp quyền hoặc không Mượn tài liệu hoặc Trạng thái khác Đã duyệt | - | Tùy chỉnh Xboss | có |
| Generate Access | ẩn khi không Có thể cấp quyền hoặc không Cấp quyền truy cập hoặc Trạng thái khác Đã duyệt | - | Tùy chỉnh Xboss | có |
| action_view_request_transfers | ẩn khi không Mượn tài liệu | - | Tùy chỉnh Xboss | có |
| action_view_request_users_access | ẩn khi không Cấp quyền truy cập | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Xem yêu cầu quyền truy cập trên Yêu cầu quyền truy cập
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Nháp
- Các bước xử lý:
  1. Hệ thống mở cửa sổ xem danh sách người dùng được cấp quyền truy cập dựa trên yêu cầu hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem yêu cầu chuyển giao trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không Mượn tài liệu
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách các bản ghi có ID yêu cầu chuyển giao khớp với ID của chứng từ hiện tại
  2. Hệ thống thiết lập quyền tạo mới là không cho phép trong ngữ cảnh hiển thị
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Submit
- Kích hoạt: nút Submit trên yêu cầu quyền truy cập
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chọn ít nhất một tài liệu hoặc người phụ trách. Thiếu thì hệ thống báo "Please select at least one document or people in charge"
- Các bước xử lý:
  1. Hệ thống kiểm tra dữ liệu tài liệu và người phụ trách
  2. Hệ thống kiểm tra thông tin nhân viên của người phụ trách
  3. Hệ thống cập nhật trạng thái thành Đã gửi
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đã gửi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reject
- Kích hoạt: nút Reject trên Yêu cầu quyền truy cập
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Từ chối
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Từ chối; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Generate Lend
- Kích hoạt: nút Generate Lend trên Mượn tài liệu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Đã duyệt. Thiếu thì hệ thống báo "không Có thể cấp quyền hoặc không Mượn tài liệu hoặc Trạng thái khác Đã duyệt"
- Các bước xử lý:
  1. Hệ thống mở cửa sổ mới để tạo yêu cầu chuyển tài liệu với các giá trị mặc định:
     - ID yêu cầu mặc định lấy từ ID của tài liệu hiện tại
     - Người nhận mặc định lấy từ Đối tác của người dùng hiện tại
     - Người gửi mặc định lấy từ Đối tác của người dùng hiện tại
     - Chủ sở hữu mặc định lấy từ ID của người dùng hiện tại
- Dữ liệu tự lấy: ID yêu cầu mặc định lấy từ ID của tài liệu hiện tại; Người nhận mặc định lấy từ Đối tác của người dùng hiện tại; Người gửi mặc định lấy từ Đối tác của người dùng hiện tại; Chủ sở hữu mặc định lấy từ ID của người dùng hiện tại
- Kết quả: chưa xác định [?]; chưa xác định [?]; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Generate Access
- Kích hoạt: nút Generate Access trên Yêu cầu quyền truy cập
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không phải là Nháp, Đã gửi, Đã duyệt hoặc Hủy.
- Các bước xử lý:
  1. Hệ thống mở giao diện cấp quyền với các thiết lập mặc định:
     - Danh sách dòng chuyển đổi trống
     - Người yêu cầu là người dùng hiện tại
     - Tùy chọn chia sẻ lấy từ trường Tùy chọn chia sẻ của yêu cầu
     - Chế độ tạo mới bị tắt
  2. Hệ thống hiển thị danh sách các yêu cầu cấp quyền có ID trùng với yêu cầu hiện tại.
- Dữ liệu tự lấy: Người yêu cầu lấy từ người dùng hiện tại; Tùy chọn chia sẻ lấy từ Tùy chọn chia sẻ
- Kết quả: mở giao diện cấp quyền; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Yêu cầu quyền truy cập
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Đã duyệt
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành Đã duyệt; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: không có
- Điều kiện trước: trạng thái Nháp. Thiếu thì hệ thống báo "You can only delete a draft request !"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của yêu cầu quyền truy cập.
  2. Hệ thống thực hiện xóa yêu cầu quyền truy cập.
- Dữ liệu tự lấy: không có
- Kết quả: xóa chứng từ; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): .

## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Số lượng phiếu điều chuyển
Công thức: Đếm số lượng bản ghi trong danh sách Phiếu điều chuyển.
Số liệu minh họa: Nếu có 3 bản ghi trong danh sách Phiếu điều chuyển, giá trị là 3.

Số lượng quyền truy cập người dùng
Công thức: Đếm số lượng bản ghi trong danh sách Quyền truy cập người dùng.
Số liệu minh họa: Nếu có 5 bản ghi trong danh sách Quyền truy cập người dùng, giá trị là 5.

Danh sách tài liệu bổ sung
Công thức: (Danh sách tài liệu trong Phiếu điều chuyển + Danh sách tài liệu trong Quyền truy cập người dùng) - Danh sách tài liệu hiện tại.
Số liệu minh họa:
- Danh sách tài liệu trong Phiếu điều chuyển: [Tài liệu A, Tài liệu B]
- Danh sách tài liệu trong Quyền truy cập người dùng: [Tài liệu B, Tài liệu C]
- Danh sách tài liệu hiện tại: [Tài liệu A]
- Kết quả: [Tài liệu B, Tài liệu C]

Có thể cấp quyền
Công thức: Là quản trị viên hoặc là Người phụ trách nội dung. [Code]

Miền lọc để yêu cầu tài liệu
Công thức: Lọc theo chủ sở hữu thuộc danh sách Người phụ trách nội dung.
Nếu Phiếu điều chuyển có giá trị là Có, hệ thống lọc thêm điều kiện Trạng thái lưu trữ là Trong kho. [Code]

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Cấp quyền truy cập, Mượn tài liệu | "The request must choose at least one option (either access or lend)" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

Người dùng có thể chỉnh sửa hoặc xóa chứng từ tùy thuộc vào trạng thái hiện tại của chứng từ và loại trường dữ liệu.

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã | Tất cả trạng thái | Không sửa tay |
| Tài liệu | Nháp | Cho phép sửa |
| Tài liệu bổ sung | Nháp | Cho phép sửa |
| Người yêu cầu | Nháp | Cho phép sửa |
| Người phụ trách nội dung | Nháp | Cho phép sửa |
| Ngày tạo yêu cầu | Nháp | Cho phép sửa |
| Cấp quyền truy cập | Nháp | Cho phép sửa |
| Mượn tài liệu | Nháp | Cho phép sửa |
| Cho phép ở mức | Nháp | Cho phép sửa |

Chi tiết điều kiện chỉnh sửa và xóa:

*   Thêm/Sửa dữ liệu:
    *   Các trường Tài liệu, Tài liệu bổ sung, Người yêu cầu, Người phụ trách nội dung, Ngày tạo yêu cầu, Cấp quyền truy cập, Mượn tài liệu và Cho phép ở mức chỉ cho phép chỉnh sửa khi chứng từ ở trạng thái Nháp.
    *   Trường Mã không cho phép chỉnh sửa thủ công trong mọi trạng thái.
    *   Trường Tài liệu bổ sung bị khóa khi luôn khóa trên một số màn hình [?].

*   Xóa chứng từ:
    *   Người dùng chỉ có thể xóa chứng từ khi chứng từ đang ở trạng thái Nháp.
    *   Hệ thống hiển thị thông báo lỗi nếu chứng từ không chọn ít nhất một tùy chọn (quyền truy cập hoặc mượn).

> **Lưu ý:** Hệ thống kiểm tra điều kiện xóa và chỉnh sửa dựa trên trạng thái hiện tại của chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động (Cron) cho nghiệp vụ này.

Hệ thống không có hành động tự động (Server Action) hoặc gửi email tự động cho yêu cầu quyền truy cập.

Hệ thống không có cấu hình theo dõi thay đổi cho yêu cầu quyền truy cập.

Hệ thống không có tác động phụ tự động cho yêu cầu quyền truy cập.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

#### Yêu cầu quyền truy cập
Hệ thống tạo Quyền truy cập của người dùng tài liệu khi thực hiện hành động liên kết.

Phiếu điều chuyển
Hệ thống tạo Phiếu điều chuyển khi thực hiện hành động liên kết.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu và quy tắc lọc bản ghi. Quyền truy cập mẫu cho phép người dùng thực hiện các thao tác Đọc, Ghi, Tạo, Xóa trên yêu cầu truy cập tài liệu. Quy tắc lọc bản ghi áp dụng cho nhóm người dùng cơ bản để giới hạn dữ liệu hiển thị.

Người dùng chỉ thấy các yêu cầu thuộc quyền quản lý hoặc có liên quan đến bản thân:
- Bản ghi có người theo dõi thuộc cấp dưới của người dùng.
- Bản ghi thuộc quyền quản lý của cấp dưới người dùng.
- Bản ghi do người dùng tạo, thuộc quyền quản lý của người dùng hoặc có người dùng trong danh sách người chịu trách nhiệm.
- Người dùng thuộc nhóm quản trị tài liệu có quyền xem và thao tác trên mọi bản ghi.

Hệ thống gộp quyền truy cập mẫu và quy tắc lọc bản ghi. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn dựa trên nhóm người dùng. Một số chức năng thực hiện vượt phân quyền để xử lý nghiệp vụ hệ thống.

Vai trò người dùng cơ bản có quyền Đọc, Ghi, Tạo, Xóa trên yêu cầu truy cập tài liệu [Code].
Vai trò quản trị tài liệu có quyền Đọc, Ghi, Tạo, Xóa trên yêu cầu truy cập tài liệu [Code].
Vai trò người dùng cơ bản chỉ có quyền Đọc trên các bản ghi thuộc quyền quản lý hoặc liên quan đến bản thân [Code].
Vai trò người dùng cơ bản không có quyền Ghi, Tạo, Xóa trên các bản ghi thuộc quyền quản lý hoặc liên quan đến bản thân [Code].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Phiếu điều chuyển | Danh sách dòng con của chứng từ | Phiếu điều chuyển |
| Quyền truy cập | Danh sách dòng con của chứng từ | Quyền truy cập của người dùng tài liệu |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-014 | Hệ thống sử dụng quyền hệ thống để tạo chứng từ chuyển đổi trong quy trình yêu cầu cấp quyền truy cập tài liệu. Việc sử dụng quyền hệ thống không làm thay đổi dữ liệu gốc của chứng từ chuyển đổi, vì hệ thống tự động tạo mới các chứng từ này. | Việc sử dụng quyền này đảm bảo hệ thống có thể tạo chứng từ khi người dùng không có quyền truy cập trực tiếp vào các loại chứng từ chuyển đổi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-016 | Hệ thống kiểm tra và ngăn chặn việc thay đổi trạng thái yêu cầu cấp quyền từ trạng thái đã phê duyệt nếu yêu cầu đó đã có quyền truy cập được phê duyệt hoặc đã có lệnh chuyển giao hoàn tất. Khi thực hiện hành động này, hệ thống tự động đưa các yêu cầu cấp quyền và lệnh chuyển giao liên quan về trạng thái bản thảo và xóa bỏ chúng. | Việc sử dụng quyền hệ thống đảm bảo quy trình nghiệp vụ được thực hiện đầy đủ và các dữ liệu liên quan được xử lý đúng quy trình. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ cần thiết để đảm bảo tính toàn vẹn của dữ liệu. |
| HT-HC-015 | Hệ thống sử dụng quyền quản trị để tạo yêu cầu truy cập tài liệu, nhưng việc gọi quyền quản trị (False) là hành vi chuẩn của Odoo khi tạo dữ liệu liên quan đến quyền truy cập. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#chuỗi-hàm-và-ghi-đè) | Giữên |
| HT-HC-017 | Trường Supporter không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#trường) | Giữ nguyên. |
| HT-HC-018 | Trường Transfers không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và lưu trữ dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/document_user_access_request.md](../../_tech/hanh_chinh/document_user_access_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
