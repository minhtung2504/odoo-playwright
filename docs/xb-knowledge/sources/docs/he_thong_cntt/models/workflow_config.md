---
title: Cấu hình quy trình
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: workflow.config
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Cấu hình quy trình

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cấu hình quy trình cho các loại chứng từ và thiết lập các danh mục quy trình.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thiết lập quy trình, xem trước tài liệu mẫu và quản lý phiên bản quy trình.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Mở quy trình, Áp dụng quy trình, Hủy quy trình, Xem phiên bản, Xem yêu cầu, Xem dữ liệu liên quan, Tạo dữ liệu liên quan, Xem trước tài liệu, Chỉnh sửa, Revision, Hủy quy trình, Áp dụng quy trình, Phiếu tạo dữ liệu liên quan, Xem danh sách phiên bản con
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi thiếu mẫu tài liệu, mô hình không hỗ trợ hoặc không chọn báo cáo.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Cấu hình quy trình: Làm thế nào để mở quy trình mới?
Cách hỏi khác: Mở quy trình; Thiết lập Workflow
Nhấn nút Mở quy trình trên Cấu hình quy trình. Hệ thống kiểm tra nếu chưa có quy trình liên kết thì sẽ tự động tạo mới một bản ghi trong Quy trình gốc từ dữ liệu hiện tại. Sau đó, hệ thống mở giao diện sơ đồ để người dùng định nghĩa quy trình. Xem mục Mở quy trình.

#### Cấu hình quy trình: Làm thế nào để tạo phiên bản mới cho quy trình?
Cách hỏi khác: Tạo phiên bản; Revision
Nhấn nút Revision trên Phiên bản. Hệ thống sẽ tìm kiếm các cấu hình con thuộc cấu hình cha của cấu hình hiện tại và sao chép dữ liệu để tạo cấu hình mới với tên theo quy tắc Tên cấu hình cha (Rev. X). Hệ thống cập nhật cấu hình hiện tại với trường Cho phép tạo là False và mở giao diện bản ghi mới. Xem mục Revision.

#### Cấu hình quy trình: Làm thế nào để hủy bỏ quy trình?
Cách hỏi khác: Hủy quy trình; Vô hiệu hóa quy trình
Nhấn nút Hủy quy trình trên Cấu hình quy trình. Hệ thống sẽ kiểm tra sự tồn tại của Quy trình và thực hiện vô hiệu hóa quy trình đó. Quy trình sẽ chuyển sang trạng thái không hoạt động. Xem mục Hủy quy trình.

#### Cấu hình quy trình: Làm thế nào để áp dụng quy trình?
Cách hỏi khác: Áp dụng quy trình; Đồng bộ hóa quy trình
Nhấn nút Áp dụng quy trình trên Cấu hình quy trình. Hệ thống kiểm tra quy trình được chọn và thực hiện đồng bộ hóa tham chiếu mô hình của quy trình. Xem mục Áp dụng quy trình.

#### Cấu hình quy trình: Tại sao không thể tạo dữ liệu liên quan?
Cách hỏi khác: Tại sao nút Tạo dữ liệu liên quan bị khóa?; Tại sao không cho phép tạo dữ liệu liên quan?
Hệ thống không cho phép tạo dữ liệu liên quan khi nút Tạo dữ liệu liên quan ở trạng thái không Cho phép tạo. Xem mục Hướng dẫn thao tác.

#### Cấu hình quy trình: Tại sao không thể xem trước tài liệu?
Cách hỏi khác: Tại sao báo lỗi khi Preview Document?; Tại sao không xem được tài liệu mẫu?
Hệ thống báo lỗi nếu thiếu dữ liệu tại trường Mẫu tài liệu, mô hình không hỗ trợ tài liệu mẫu hoặc chưa chọn báo cáo. Xem mục Preview Document.

#### Cấu hình quy trình: Làm thế nào để xem danh sách các phiên bản con?
Cách hỏi khác: Xem danh sách phiên bản con; Xem danh sách phiên bản
Nhấn nút Xem danh sách phiên bản con trên Cấu hình quy trình. Hệ thống sẽ mở cửa sổ xem danh sách các phiên bản con của quy trình hiện tại khi Số phiên bản là 0. Xem mục Xem danh sách phiên bản con.

#### Cấu hình quy trình: Làm thế nào để hệ thống tự động lấy tên cho cấu hình mới khi nhấn nút Revision?
Cách hỏi khác: Tên cấu hình mới lấy từ đâu?; Khi bấm nút Revision thì tên lấy từ đâu?
Tên lấy từ cấu hình cha.
Xem mục Nút bấm và chức năng.

#### Cấu hình quy trình: Làm thế nào để hệ thống tự động lấy dữ liệu cho trường Tài liệu chính khi nhấn nút Preview Document?
Cách hỏi khác: Tài liệu chính lấy từ đâu khi xem trước tài liệu?; Khi bấm nút Preview Document thì Tài liệu chính lấy từ đâu?
Tài liệu chính lấy từ Tài liệu chính.
Xem mục Nút bấm và chức năng.

#### Cấu hình quy trình: Làm thế nào để hệ thống tự động tạo quy trình mới khi nhấn nút Mở quy trình?
Cách hỏi khác: Quy trình lấy từ đâu khi mở quy trình?; Khi bấm nút Mở quy trình thì hệ thống lấy dữ liệu gì để tạo mới?
Quy trình lấy từ dữ liệu chuẩn bị của Cấu hình quy trình.
Xem mục Nút bấm và chức năng.

#### Cấu hình quy trình: Làm thế nào để hệ thống tự động lấy dữ liệu cho trường Quy trình khi nhấn nút Mở quy trình?
Cách hỏi khác: Quy trình lấy từ đâu khi mở quy trình?; Khi bấm nút Mở quy trình thì hệ thống lấy dữ liệu gì để tạo mới?
Quy trình lấy từ dữ liệu chuẩn bị của Cấu hình quy trình.
Xem mục Nút bấm và chức năng.

#### Cấu hình quy trình: Làm thế nào để hệ thống tự động lấy dữ liệu cho trường Quy trình khi nhấn nút Phiếu tạo dữ liệu liên quan?
Cách hỏi khác: Trường quy trình lấy từ đâu khi tạo dữ liệu liên quan?; Quy trình lấy từ đâu khi bấm nút tạo dữ liệu liên quan?
Trường quy trình lấy từ trường cấu hình quy trình hoặc trường quy trình chi phí.
Xem mục Nút bấm và chức năng.

#### Cấu hình quy trình: Làm thế nào để hệ thống tự động lấy dữ liệu cho trường Tài liệu chính khi nhấn nút Preview Document?
Cách hỏi khác: Tài liệu chính lấy từ đâu khi xem trước tài liệu?; Khi bấm nút Preview Document thì Tài liệu chính lấy từ đâu?
Tài liệu chính lấy từ Tài liệu chính.
Xem mục Nút bấm và chức năng.

#### Cấu hình quy trình: Làm thế nào để hệ thống tự động lấy tên cho cấu hình mới khi nhấn nút Revision?
Cách hỏi khác: Tên cấu hình mới lấy từ đâu?; Khi bấm nút Revision thì tên lấy từ đâu?
Tên lấy từ cấu hình cha.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu WorkFollow ‣ Configuration ‣ Workflow Config hoặc Approval ‣ Configuration ‣ Workflow Config để thiết lập quy trình.

Các danh mục cần khai báo trước bao gồm:
*   Module ID
*   Loại
*   Workflow
*   Công ty
*   Thuộc phiên bản
*   Trường quy trình
*   TK đối ứng
*   Đối tượng thụ hưởng
*   Nhật ký cho hóa đơn không hợp lệ
*   Tài liệu chính
*   Tài liệu cần ký
*   Nhật ký mặc định
*   Nhật ký giữ lại bảo hành
*   Nhật ký thu hồi hỗ trợ tài chính
*   Nhật ký mua hàng

Hệ thống không có quy định về cách cấp số chứng từ.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Xem trước tài liệu: Nhấn nút Xem trước tài liệu để hệ thống cập nhật trường Tài liệu chính.
2. Mở quy trình: Nhấn nút Mở quy trình để hệ thống cập nhật trường Quy trình.
3. Áp dụng quy trình: Nhấn nút Áp dụng quy trình khi hệ thống xác định Module ID hoặc Quy trình là sai và Áp dụng quy trình là đúng.
4. Hủy quy trình: Nhấn nút Hủy quy trình khi hệ thống xác định Module ID hoặc Quy trình là sai và Áp dụng quy trình là sai.
5. Xem phiên bản: Nhấn nút Xem phiên bản khi Số phiên bản là 0.
6. Xem yêu cầu: Nhấn nút Xem yêu cầu.
7. Xem dữ liệu liên quan: Nhấn nút Xem dữ liệu liên quan.
8. Tạo dữ liệu liên quan: Nhấn nút Tạo dữ liệu liên quan khi hệ thống xác định không Cho phép tạo.
9. Chỉnh sửa: Nhấn nút Chỉnh sửa để xem Phiên bản.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Mở quy trình | - | - |
| - | - | Áp dụng quy trình | - | Module ID hoặc Quy trình là sai và Áp dụng quy trình là đúng |
| - | - | Hủy quy trình | - | Module ID hoặc Quy trình là sai và Áp dụng quy trình là sai |
| - | - | Xem phiên bản | - | Số phiên bản là 0 |
| - | - | Xem yêu cầu | - | - |
| - | - | Xem dữ liệu liên quan | - | - |
| - | - | Tạo dữ liệu liên quan | - | không Cho phép tạo |
| - | - | Xem trước tài liệu | - | - |
| - | - | Chỉnh sửa | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Workflow Config.
2. Chọn Overview.
3. Nhấn nút Preview Document để xem nội dung Tài liệu chính.
4. Nhấn nút Mở quy trình để thiết lập Workflow.
5. Nhấn nút Xem yêu cầu để xem yêu cầu.
6. Nhấn nút Xem dữ liệu liên quan để xem dữ liệu liên quan.
7. Nhấn nút Mở phiên bản quy trình khi Số phiên bản là 0.
Kết quả: Hệ thống hiển thị các thông tin cấu hình quy trình.

### Áp dụng quy trình
1. Nhấn nút Áp dụng quy trình khi không có Module ID hoặc Workflow bị sai và nút Áp dụng quy trình là đúng.
Kết quả: Hệ thống cập nhật cấu hình quy trình.

### Hủy quy trình
1. Nhấn nút Hủy quy trình khi không có Module ID hoặc Workflow bị sai và nút Áp dụng quy trình là sai.
Kết quả: Hệ thống hủy bỏ cấu hình quy trình.

> **Lưu ý:** Hệ thống không cho phép tạo dữ liệu liên quan khi nút **Tạo dữ liệu liên quan** ở trạng thái không Cho phép tạo.

## Kịch bản minh họa

Kịch bản này mô tả quy trình hệ thống xuất file PDF từ báo cáo đã chọn và cập nhật vào bản ghi.
1. Người dùng nhấn nút Xem trước tài liệu.
2. Hệ thống kiểm tra trường Tệp đính kèm mẫu. Nếu không có dữ liệu, hệ thống báo lỗi.
3. Hệ thống kiểm tra xem mô hình dữ liệu có hỗ trợ tài liệu mẫu hay không. Nếu không hệ thống báo lỗi.
4. Hệ thống kiểm tra trường Báo cáo cần ký. Nếu không có báo cáo nào được chọn, hệ thống báo lỗi.
5. Hệ thống đánh dấu tài liệu mẫu là đúng.
6. Hệ thống lấy báo cáo từ trường Tài liệu cần ký.
7. Hệ thống kết xuất file PDF từ báo cáo dựa trên tài liệu mẫu.
8. Hệ thống bỏ đánh dấu tài liệu mẫu là đúng.
9. Hệ thống kiểm tra trường Tài liệu chính:
   - Nếu có dữ liệu tại trường Tài liệu chính, hệ thống cập nhật nội dung file PDF vào trường này.
   - Nếu không có dữ liệu tại trường Tài liệu chính, hệ thống tạo mới một bản ghi đính kèm với tên là Sample Document và gán vào trường Tài liệu chính.
10. Hệ thống cập nhật lại trạng thái bản ghi về trạng thái bình thường sau khi hoàn tất quá trình xem trước.

Kết quả:
- Trường Tài liệu chính được cập nhật giá trị mới.
- Hệ thống sinh chứng từ ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi theo trường cấu hình.

### Mở quy trình mới
Kịch bản này mô tả việc hệ thống tự động tạo quy trình mới khi người dùng bắt đầu định nghĩa quy trình.
1. Người dùng nhấn nút Mở quy trình.
2. Hệ thống kiểm tra nếu chưa có quy trình liên kết.
3. Hệ thống tạo mới quy trình dựa trên dữ liệu hiện tại của Cấu hình quy trình.
4. Hệ thống cập nhật ID quy trình mới vào Cấu hình quy trình.
5. Hệ thống mở giao diện sơ đồ quy trình.

Kết quả:
- Trường Quy trình được cập nhật giá trị mới.
- Hệ thống sinh quy trình mới ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (69 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên Workflow | Workflow Name | Đặt tên cho quy trình. | Tùy chỉnh Xboss |
| Kích họat | Active | Kích hoạt hoặc vô hiệu hóa quy trình. | Tùy chỉnh Xboss |
| Hình ảnh | Image | Hiển thị hình ảnh đại diện cho quy trình. | Tùy chỉnh Xboss |
| Module ID | Module ID | Chọn mô hình dữ liệu áp dụng cho quy trình. | Tùy chỉnh Xboss |
| Tên đối tượng | Model Name | Tên đối tượng quản lý quy trình. | Tùy chỉnh Xboss |
| Loại | Category | Phân loại quy trình. | Tùy chỉnh Xboss |
| Workflow | Workflow | Liên kết với quy trình gốc. | Tùy chỉnh Xboss |
| Mã | Code | Mã định danh của quy trình. | Tùy chỉnh Xboss |
| Trình tự | Sequence | Xác định thứ tự hiển thị của quy trình. | Tùy chỉnh Xboss |
| Loại | Type | Chọn loại quy trình. | Tùy chỉnh Xboss |
| Diễn giải | Description | Mô tả chi tiết về quy trình. | Tùy chỉnh Xboss |
| Áp dụng quy trình | Active Workflow | Xác định quy trình có đang áp dụng hay không. | Tùy chỉnh Xboss |
| Yêu cầu | Requirement | Danh sách các mẫu tài liệu yêu cầu. | Tùy chỉnh Xboss |
| Lọc | Domain | Điều kiện lọc dữ liệu của quy trình. | Tùy chỉnh Xboss |
| Nhóm theo dõi | Allowed Groups | Nhóm người dùng có quyền xem quy trình. | Tùy chỉnh Xboss |
| Người theo dõi | Allowed Users | Danh sách người dùng được quyền xem quy trình. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lý quy trình. | Tùy chỉnh Xboss |
| SL yêu cầu đình kèm | Requirement Count | Số lượng yêu cầu đính kèm. | Tùy chỉnh Xboss |
| Cho phép tạo | Allow Create | Cho phép tạo mới quy trình. | Tùy chỉnh Xboss |
| SL chứng từ liên quan | Related Count | Số lượng chứng từ liên quan. | Tùy chỉnh Xboss |
| Đa công ty | Allowed Companies | Danh sách công ty có quyền xem quy trình. | Tùy chỉnh Xboss |
| Thuộc phiên bản | Revision of | Liên kết với phiên bản quy trình cha. | Tùy chỉnh Xboss |
| Số phiên bản | Revision Count | Số phiên bản của quy trình. | Tùy chỉnh Xboss |
| Phiên bản | Revisions | Danh sách các phiên bản con. | Tùy chỉnh Xboss |
| Tự động | Automatic | Kích hoạt chế độ chạy tự động. | Tùy chỉnh Xboss |
| Trường quy trình | Field Workflow | Trường dữ liệu quy trình. | Tùy chỉnh Xboss |
| Lọc mô hình | Filter Models | Danh sách mô hình cần lọc. | Tùy chỉnh Xboss |
| Lọc theo tiền tố tài khoản | Filter Account Prefix | Lọc theo tiền tố tài khoản. | Tùy chỉnh Xboss |
| Liên kết hướng dẫn sử dụng | User Manual Link | Liên kết đến hướng dẫn sử dụng. | Tùy chỉnh Xboss |
| Hiển thị ở trang | Display in Page | Vị trí hiển thị trên trang. | Tùy chỉnh Xboss |
| Đã thanh toán bởi | Paid By | Phương thức thanh toán. | Tùy chỉnh Xboss |
| TK đối ứng | Corresponding Account | Tài khoản đối ứng. | Tùy chỉnh Xboss |
| Số ngày chu kỳ thanh toán tối thiểu | Minimum Payment Cycle Days | Số ngày tối thiểu của chu kỳ thanh toán. | Tùy chỉnh Xboss |
| Tự động ghi sổ | Auto Post Entries | Kích hoạt tự động ghi sổ. | Tùy chỉnh Xboss |
| Cho phép ĐNTT chạy song song | Allow Multi Request | Cho phép chạy nhiều yêu cầu thanh toán song song. | Tùy chỉnh Xboss |
| Cho phép thanh toán vượt số tiền gốc | Allow Over Origin Amount | Cho phép thanh toán vượt số tiền gốc. | Tùy chỉnh Xboss |
| Kế toán thanh toán | Payment Accountants | Danh sách kế toán thanh toán. | Tùy chỉnh Xboss |
| Đối tượng thụ hưởng | Partner | Đối tượng thụ hưởng. | Tùy chỉnh Xboss |
| Chuyên viên kế toán | Responsible Accountants | Danh sách chuyên viên kế toán. | Tùy chỉnh Xboss |
| Khóa số tiền trên tham chiếu | Lock Reference Amount | Khóa số tiền trên tham chiếu. | Tùy chỉnh Xboss |
| Khóa số tiền tham chiếu tại trạng thái | Lock Reference Amount in Nodes | Khóa số tiền tham chiếu tại các nút quy trình. | Tùy chỉnh Xboss |
| Nhật ký cho hóa đơn không hợp lệ | Invalid Journal | Nhật ký dành cho hóa đơn không hợp lệ. | Tùy chỉnh Xboss |
| Cho phép không cần thanh toán | Allow No Payment | Cho phép thực hiện quy trình không cần thanh toán. | Tùy chỉnh Xboss |
| Phương thức chuyển công nợ | Transfer Partner Mode | Chọn phương thức chuyển công nợ. | Tùy chỉnh Xboss |
| Phương thức đề nghị | Request Mode | Chọn phương thức xử lý yêu cầu tuần tự hoặc song song. | Tùy chỉnh Xboss |
| Chặn hoàn ứng có tổng chi phí lớn hơn tạm ứng | Block Settlement Exceeding Advance | Chặn hoàn ứng có tổng chi phí vượt quá số tiền tạm ứng. | Tùy chỉnh Xboss |
| Chữ ký trên tài liệu | Document Sign | Danh sách các chữ ký trên tài liệu. | Tùy chỉnh Xboss |
| Tài liệu chính | Main Attachment | Tài liệu chính của yêu cầu. | Tùy chỉnh Xboss |
| Tài liệu mẫu | Document Sample | Tài liệu mẫu cho loại yêu cầu. | Tùy chỉnh Xboss |
| Tài liệu cần ký | Document to Sign | Tài liệu cần ký trong yêu cầu. | Tùy chỉnh Xboss |
| SL chữ ký trên 1 hàng | Number of signatures per row | Số lượng chữ ký hiển thị trên mỗi hàng. | Tùy chỉnh Xboss |
| Outstanding Items by Assigned Projects | Outstanding Items by Assigned Projects | - | Tùy chỉnh Xboss |
| Cấn trừ cùng số chứng từ | Outstanding Same Reference | Cho phép cấn trừ cùng số chứng từ. | Tùy chỉnh Xboss |
| Outstanding Same Beneficiary | Outstanding Same Beneficiary | Cho phép cấn trừ cùng đối tượng thụ hưởng. | Tùy chỉnh Xboss |
| Cho phép thanh toán trực tiếp công nợ phải trả | Allow Direct Payable Payment | Cho phép thanh toán trực tiếp công nợ phải trả. | Tùy chỉnh Xboss |
| Nhật ký mặc định | Default Journal | Nhật ký mặc định cho quy trình. | Tùy chỉnh Xboss |
| Chi phí có hóa đơn | Expense Has Invoice | Xác định chi phí có hóa đơn hay không. | Tùy chỉnh Xboss |
| Cho phép nhập đơn giá bằng 0 | Allow Price Unit is Zero | Cho phép nhập đơn giá bằng 0. | Tùy chỉnh Xboss |
| Cho phép thanh toán giữ lại bảo hành | Allow Retention | Cho phép thanh toán giữ lại bảo hành. | Tùy chỉnh Xboss |
| Nhật ký giữ lại bảo hành | Retention Journal | Nhật ký dành cho khoản giữ lại bảo hành. | Tùy chỉnh Xboss |
| Cho phép thu hồi hỗ trợ tài chính | Allow Recovery | Cho phép thu hồi hỗ trợ tài chính. | Tùy chỉnh Xboss |
| Nhật ký thu hồi hỗ trợ tài chính | Recovery Journal | Nhật ký dành cho khoản thu hồi hỗ trợ tài chính. | Tùy chỉnh Xboss |
| Là hỗ trợ tài chính ? | Is Financial Support ? | - | Tùy chỉnh Xboss |
| Cho phép thay đổi đối tượng ghi nhận công nợ | Allow Payable Recognition | Cho phép thay đổi đối tượng ghi nhận công nợ. | Tùy chỉnh Xboss |
| Đối tượng ghi nhận công nợ | Partner Recognition | Danh sách đối tượng ghi nhận công nợ. | Tùy chỉnh Xboss |
| Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp | Display Recognition in Draft | Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp. | Tùy chỉnh Xboss |
| Là hợp đồng liên danh ? | Is Joint Venture Agreement ? | - | Tùy chỉnh Xboss |
| Nhật ký mua hàng | Purchase Journal | Nhật ký dành cho việc mua hàng. | Tùy chỉnh Xboss |
| Bộ thuế hóa đơn | Bill Taxes | Danh sách các bộ thuế áp dụng cho hóa đơn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên Workflow | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kích họat | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Hình ảnh | Người dùng nhập | - | - | Luôn sửa được |
| Module ID | Người dùng nhập | điền khi đổi Loại | Khi theo điều kiện trên màn hình | Luôn sửa được |
| Tên đối tượng | Tự lấy | lấy từ Module ID | - | Không sửa tay (tự tính hoặc tự lấy) |
| Loại | Người dùng nhập | - | - | Luôn sửa được |
| Workflow | Người dùng nhập | - | - | Luôn sửa được |
| Mã | Người dùng nhập | - | - | Luôn sửa được |
| Trình tự | Người dùng nhập | - | - | Luôn sửa được |
| Loại | Người dùng nhập | mặc định Tổng quát | - | Luôn sửa được |
| Diễn giải | Người dùng nhập | - | - | Luôn sửa được |
| Áp dụng quy trình | Tự tính | tự tính từ Workflow (có lưu) | - | Luôn sửa được |
| Yêu cầu | Người dùng nhập | - | - | Luôn sửa được |
| Lọc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Nhóm theo dõi | Người dùng nhập | - | - | Luôn sửa được |
| Người theo dõi | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | - | - | Luôn sửa được |
| SL yêu cầu đình kèm | Tự tính | tự tính | - | Luôn sửa được |
| Cho phép tạo | Người dùng nhập | mặc định True | - | Luôn sửa được |
| SL chứng từ liên quan | Tự tính | tự tính từ Module ID | - | Luôn sửa được |
| Đa công ty | Người dùng nhập | - | - | Luôn sửa được |
| Thuộc phiên bản | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Số phiên bản | Tự tính | tự tính | - | Luôn sửa được |
| Phiên bản | Người dùng nhập | - | - | Luôn sửa được |
| Tự động | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Trường quy trình | Hệ thống điền | - | - | Không sửa tay |
| Lọc mô hình | Người dùng nhập | - | - | Luôn sửa được |
| Lọc theo tiền tố tài khoản | Người dùng nhập | - | - | Luôn sửa được |
| Liên kết hướng dẫn sử dụng | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị ở trang | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Đã thanh toán bởi | Người dùng nhập | mặc định Công ty; điền khi đổi Loại | - | Luôn sửa được |
| TK đối ứng | Người dùng nhập | - | - | Luôn sửa được |
| Số ngày chu kỳ thanh toán tối thiểu | Người dùng nhập | mặc định -1 | - | Luôn sửa được |
| Tự động ghi sổ | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Cho phép ĐNTT chạy song song | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Cho phép thanh toán vượt số tiền gốc | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Kế toán thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Đối tượng thụ hưởng | Người dùng nhập | - | - | Luôn sửa được |
| Chuyên viên kế toán | Người dùng nhập | - | - | Luôn sửa được |
| Khóa số tiền trên tham chiếu | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Khóa số tiền tham chiếu tại trạng thái | Người dùng nhập | - | - | Luôn sửa được |
| Nhật ký cho hóa đơn không hợp lệ | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép không cần thanh toán | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Phương thức chuyển công nợ | Người dùng nhập | mặc định Bút toán riêng lẻ (Một thành một) | - | Luôn sửa được |
| Phương thức đề nghị | Người dùng nhập | mặc định Tuần tự | - | Luôn sửa được |
| Chặn hoàn ứng có tổng chi phí lớn hơn tạm ứng | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Chữ ký trên tài liệu | Tự tính | tự tính từ Workflow (có lưu) | - | Luôn sửa được |
| Tài liệu chính | Người dùng nhập | - | - | Luôn sửa được |
| Tài liệu mẫu | Tự tính | tự tính từ Module ID | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tài liệu cần ký | Tự tính | tự tính từ Yêu cầu | - | Không sửa tay (tự tính hoặc tự lấy) |
| SL chữ ký trên 1 hàng | Người dùng nhập | mặc định 3 chữ ký | Khi Tài liệu cần ký | Luôn sửa được |
| Outstanding Items by Assigned Projects | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Cấn trừ cùng số chứng từ | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Outstanding Same Beneficiary | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Cho phép thanh toán trực tiếp công nợ phải trả | Tự tính | mặc định False; tự tính từ Loại, Đã thanh toán bởi, Loại, Đã thanh toán bởi (có lưu) | - | Luôn sửa được |
| Nhật ký mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Chi phí có hóa đơn | Tự tính | tự tính từ Loại, Đã thanh toán bởi, Cho phép thanh toán trực tiếp công nợ phải trả (có lưu) | - | Luôn sửa được |
| Cho phép nhập đơn giá bằng 0 | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép thanh toán giữ lại bảo hành | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Nhật ký giữ lại bảo hành | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép thu hồi hỗ trợ tài chính | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Nhật ký thu hồi hỗ trợ tài chính | Người dùng nhập | - | - | Luôn sửa được |
| Là hỗ trợ tài chính ? | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Cho phép thay đổi đối tượng ghi nhận công nợ | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Đối tượng ghi nhận công nợ | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Là hợp đồng liên danh ? | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Nhật ký mua hàng | Người dùng nhập | - | - | Luôn sửa được |
| Bộ thuế hóa đơn | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tổng quát | Chứng từ loại tổng quát |
| Đề nghị tạm ứng | Chứng từ loại đề nghị tạm ứng |
| Thanh toán | Thanh toán |
| Hoàn ứng | Hoàn ứng |
| Yêu cầu thanh toán | Yêu cầu thanh toán |
| Tạm ứng nhà cung cấp | Tạm ứng nhà cung cấp |

Giá trị của Đã thanh toán bởi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhân viên | Đanh toán bởi nhân viên |
| Công ty | Thanh toán bởi công ty |

Giá trị của Phương thức chuyển công nợ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bút toán gộp (Nhiều thành một) | B duyệt toán gộp |
| Bút toán riêng lẻ (Một thành một) | Bút toán riêng lẻ |

Giá trị của Phương thức đề nghị:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tuần tự | Đề nghị tuần tự |
| Song song | Đề nghị song song |

Giá trị của SL chữ ký trên 1 hàng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| 3 chữ ký | Số lượng chữ ký là 3 |
| 4 chữ ký | Số lượng chữ ký là 4 |

## Giá trị tự động điền

Lúc tạo mới:
- Kích họat: mặc định True
- Loại: mặc định Tổng quát
- Lọc: mặc định tính lúc tạo mới [Code]
- Cho phép tạo: mặc định True
- Tự động: mặc định False
- Hiển thị ở trang: mặc định 1
- Đã thanh toán bởi: mặc định Công ty; điền khi đổi Loại
- Số ngày chu kỳ thanh toán tối thiểu: mặc định -1
- Tự động ghi sổ: mặc định True
- Cho phép ĐNTT chạy song song: mặc định True
- Cho phép thanh toán vượt số tiền gốc: mặc định False
- Khóa số tiền trên tham chiếu: mặc định False
- Cho phép không cần thanh toán: mặc định False
- Phương thức chuyển công nợ: mặc định Bút toán riêng lẻ (Một thành một)
- Phương thức đề nghị: mặc định Tuần tự
- Chặn hoàn ứng có tổng chi phí lớn hơn tạm ứng: mặc định False
- SL chữ ký trên 1 hàng: mặc định 3 chữ ký
- Outstanding Items by Assigned Projects: mặc định False
- Cấn trừ cùng số chứng từ: mặc định True
- Outstanding Same Beneficiary: mặc định False
- Cho phép thanh toán trực tiếp công nợ phải trả: mặc định False; tự tính từ Loại, Đã thanh toán bởi, Loại, Đã thanh toán bởi (có lưu)
- Cho phép thanh toán giữ lại bảo hành: mặc định False
- Cho phép thu hồi hỗ trợ tài chính: mặc định False
- Là hỗ trợ tài chính ?: mặc định False
- Cho phép thay đổi đối tượng ghi nhận công nợ: mặc định False
- Hiển thị đối tượng ghi nhận công nợ ở trạng thái nháp: mặc định False
- Là hợp đồng liên danh ?: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại: hệ thống điền Đã thanh toán bởi, Module ID

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Cho phép thanh toán trực tiếp công nợ phải trả, Áp dụng quy trình, Chữ ký trên tài liệu, Chi phí có hóa đơn

Khi bấm nút:
- action_open_workflow: ghi Workflow
- Preview Document: ghi Tài liệu chính

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Revision | ẩn khi Phiên bản | - | Tùy chỉnh Xboss | có |
| action_open_workflow | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_apply_workflow | ẩn khi không Module ID hoặc Workflow là sai hoặc Áp dụng quy trình là đúng | - | Tùy chỉnh Xboss | có |
| action_cancel_workflow | ẩn khi không Module ID hoặc Workflow là sai hoặc Áp dụng quy trình là sai | - | Tùy chỉnh Xboss | có |
| action_open_workflow_revision | ẩn khi Số phiên bản là 0 | - | Tùy chỉnh Xboss | có |
| action_open_workflow_requirement | luôn hiện | - | Tùy chỉnh Xboss | chưa lập |
| action_open_related_data | luôn hiện | - | Tùy chỉnh Xboss | có |
| create_related_data | ẩn khi không Cho phép tạo | - | Tùy chỉnh Xboss | có |
| Preview Document | luôn hiện | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Mở dữ liệu liên quan trên Cấu hình quy trình
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu bản ghi thuộc loại bảng tính chi phí hoặc tạm ứng nhân viên
  2. Hệ thống xác định hành động tương ứng dựa trên loại bảng
  3. Hệ thống thiết lập tên hiển thị của hành động
  4. Hệ thống cập nhật ngữ cảnh để lọc dữ liệu theo ID của bản ghi hiện tại
  5. Hệ thống cập nhật ID quy trình làm việc vào ngữ cảnh
  6. Hệ thống trả về hành động để mở giao diện tương ứng
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Preview Document
- Kích hoạt: nút Preview Document trên Cấu hình quy trình
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Phải có dữ liệu tại trường Mẫu tài liệu. Nếu thiếu hệ thống báo "No document sample found. Please create a document sample first. Or you do not have the permission to view data from the selected model. Please check if you have been granted the necessary access rights."
  - Mô hình phải hỗ trợ tài liệu mẫu. Nếu không hệ thống báo "Model don't support sample document."
  - Phải chọn báo cáo trước. Nếu thiếu hệ thống báo "No report found. Please select a report first."
- Các bước xử lý:
  1. Hệ thống đánh dấu tài liệu mẫu là đúng.
  2. Hệ thống lấy báo cáo từ trường Tài liệu cần ký.
  3. Hệ thống kết xuất file PDF từ báo cáo dựa trên tài liệu mẫu.
  4. Hệ thống bỏ đánh dấu tài liệu mẫu là đúng.
  5. Nếu có dữ liệu tại trường Tài liệu chính, hệ thống cập nhật nội dung file PDF vào trường này.
  6. Nếu không có dữ liệu tại trường Tài liệu chính, hệ thống tạo mới một bản ghi đính kèm với tên là Sample Document và gán vào trường Tài liệu chính.
- Dữ liệu tự lấy: Tài liệu chính lấy từ Tài liệu chính
- Kết quả: Tài liệu chính đổi giá trị; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở quy trình trên Cấu hình quy trình
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu chưa có quy trình liên kết
  2. Hệ thống tạo mới quy trình dựa trên dữ liệu hiện tại của Cấu hình quy trình
  3. Hệ thống cập nhật ID quy trình mới vào Cấu hình quy trình
  4. Hệ thống mở giao diện sơ đồ quy trình
- Dữ liệu tự lấy: Quy trình lấy từ dữ liệu chuẩn bị của Cấu hình quy trình
- Kết quả: Quy trình được cập nhật; sinh quy trình mới ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Revision
- Kích hoạt: nút Revision trên Phiên bản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống tìm kiếm các cấu hình con thuộc cấu hình cha của cấu hình hiện tại.
  2. Hệ thống sao chép dữ liệu từ cấu hình hiện tại để tạo cấu hình mới.
  3. Tên của cấu hình mới được đặt theo định dạng: Tên cấu hình cha (Rev. X), trong đó X là số thứ tự của cấu hình con cộng thêm 1.
  4. Hệ thống thiết lập cấu hình mới với trường Cho phép tạo là True và gán cấu hình hiện tại làm cấu hình cha.
  5. Hệ thống cập nhật cấu hình hiện tại với trường Cho phép tạo là False.
  6. Hệ thống mở giao diện biểu mẫu của cấu hình mới và thiết lập ngữ cảnh không cho phép tạo mới.
- Dữ liệu tự lấy: Tên lấy từ cấu hình cha
- Kết quả: sinh cấu hình mới ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Hủy quy trình trên Cấu hình quy trình
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Quy trình phải được chọn. Thiếu thì hệ thống báo "No workflow found"
- Các bước xử lý:
  1. Hệ thống kiểm tra sự tồn tại của Quy trình
  2. Hệ thống thực hiện vô hiệu hóa Quy trình
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Quy trình chuyển sang trạng thái không hoạt động; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Áp dụng quy trình trên Cấu hình quy trình
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Áp dụng quy trình phải là đúng. Thiếu thì hệ thống báo "No workflow found"
- Các bước xử lý:
  1. Hệ thống kiểm tra xem có quy trình được chọn hay không.
  2. Hệ thống đồng bộ hóa tham chiếu mô hình của quy trình.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Phiếu tạo dữ liệu liên quan trên Cấu hình quy trình
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định trường quy trình dựa trên thuộc tính tự động: nếu không tự động thì lấy trường cấu hình quy trình, nếu tự động thì lấy trường quy trình chi phí [Code]
  2. Hệ thống tìm kiếm hành động cửa sổ cho loại chứng từ hiện tại: nếu là bảng chi phí thì lấy hành động bảng chi phí, nếu là bảng tạm ứng nhân viên thì lấy hành động yêu cầu tạm ứng [Code]
  3. Hệ thống thiết lập ngữ cảnh để chọn bản ghi hiện tại làm mặc định và gán ID quy trình hiện tại vào dữ liệu mới [Code]
  4. Hệ thống mở giao diện biểu mẫu của chứng từ liên quan
- Dữ liệu tự lấy: trường quy trình lấy từ trường cấu hình quy trình hoặc trường quy trình chi phí [Code]
- Kết quả: mở giao diện chứng từ liên quan; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem danh sách phiên bản con trên Cấu hình quy trình
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số phiên bản là 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ xem danh sách các phiên bản con của quy trình hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): action_open_workflow_requirement.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Bộ thuế hóa đơn | "Bill taxes %(first)s and %(second)s have the same rate for company %(company)s; keep only one so Get Bills knows which to use." | [?] |
| Bấm nút action_apply_workflow | "No workflow found" | [?] |
| Bấm nút action_cancel_workflow | "No workflow found" | [?] |
| Bấm nút action_open_related_data | "No action found for this model" | [?] |
| Bấm nút Preview Document | "No document sample found. Please create a document sample first. Or you do not have the permission to view data from the selected model. Please check if you have been granted the necessary access rights." | [?] |
| Bấm nút Preview Document | "Model don't support sample document." | [?] |
| Bấm nút Preview Document | "No report found. Please select a report first." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên đối tượng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Thuộc phiên bản | - | Khóa khi luôn khóa trên một số màn hình |
| Trường quy trình | - | Không sửa tay |
| Tài liệu mẫu | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tài liệu cần ký | - | Không sửa tay (tự tính hoặc tự lấy) |

Chi tiết điều kiện chỉnh sửa và xóa:

*   Thêm mới: Chưa xác định [?].
*   Xóa: Chưa xác định [?].
*   Chỉnh sửa: Hệ thống ngăn chặn việc thay đổi Chế độ quy trình sang dạng Tuần tự nếu đã có nhiều Bản kê chi phí liên kết với quy trình đó.

> **Lưu ý:** Hệ thống hiển thị thông báo khi phát hiện các loại thuế có cùng tỷ lệ cho một công ty; chỉ giữ lại một loại để hệ thống biết cần sử dụng loại nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thiết lập Cấu hình quy trình, hệ thống hỗ trợ các hành động liên kết và tạo dữ liệu sau:

#### Thiết lập quy trình
Khi người dùng thực hiện hành động mở quy trình, hệ thống kiểm tra trường Quy trình của bản ghi hiện tại. Nếu trường này chưa có giá trị, hệ thống tự động tạo mới một bản ghi trong Quy trình gốc với dữ liệu chuẩn bị từ bản ghi hiện tại. Sau đó, hệ thống mở giao diện sơ đồ để người dùng định nghĩa quy trình.

#### Tạo phiên bản quy trình
Hệ thống cho phép tạo phiên bản mới từ quy trình hiện tại. Khi thực hiện hành động tạo phiên bản:
* Hệ thống xác định quy trình cha của bản ghi hiện tại.
* Hệ thống tìm kiếm các bản ghi trong Cấu hình quy trình là con của quy trình cha đó.
* Hệ thống tạo mới một bản ghi trong Cấu hình quy trình với tên được đặt theo quy tắc: Tên của quy trình cha kèm theo số thứ tự phiên bản (số lượng bản ghi con cộng 1).
* Hệ thống cập nhật bản ghi hiện tại để không cho phép tạo thêm bản ghi mới.
* Hệ thống mở giao diện biểu mẫu của bản ghi mới vừa tạo.

#### Xem trước tài liệu mẫu
Khi thực hiện hành động xem trước tài liệu, hệ thống thực hiện các bước sau:
1. Kiểm tra trường Tệp đính kèm mẫu. Nếu không có dữ liệu, hệ thống báo lỗi.
2. Kiểm tra xem mô hình dữ liệu có hỗ trợ tài liệu mẫu hay không.
3. Hệ thống cập nhật trạng thái bản ghi là tài liệu mẫu.
4. Hệ thống kiểm tra trường Báo cáo cần ký. Nếu không có báo cáo nào được chọn, hệ thống báo lỗi.
5. Hệ thống xuất file PDF từ báo cáo đã chọn.
6. Nếu có trường Tệp đính kèm chính, hệ thống cập nhật nội dung file PDF vào trường này.
7. Nếu không có trường Tệp đính kèm chính, hệ thống tạo mới một bản ghi trong Tệp đính kèm với tên là "Sample Document" và lưu nội dung file PDF.
8. Hệ thống cập nhật lại trạng thái bản ghi về trạng thái bình thường sau khi hoàn tất quá trình xem trước.

> **Lưu ý:** Các hành động liên quan đến việc áp dụng trường và giao diện quy trình cho các chứng từ khác chưa được xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Workflow Manager | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị quy trình có quyền Đọc, Ghi, Tạo và Xóa trên cấu hình quy trình. Người dùng thông thường chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người để đảm bảo tính bảo mật dữ liệu. Hệ thống kiểm tra đồng thời các điều kiện: bản ghi không thuộc nhóm nào hoặc thuộc nhóm của người dùng hiện tại, và bản ghi không thuộc về người dùng nào hoặc thuộc về người dùng hiện tại. Đồng thời, hệ thống lọc theo công ty dựa trên trường công ty có trên mẫu.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng chạy với quyền hệ thống để vượt phân quyền khi cần xử lý dữ liệu chung.

Vai trò Quản trị quy trình có quyền thực hiện các thao tác quản trị cấu hình. Vai trò người dùng thông thường chỉ có quyền xem dữ liệu [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Yêu cầu | Danh sách dòng con của chứng từ | Tài liệu yêu cầu mẫu |
| Phiên bản | Danh sách dòng con của chứng từ | Cấu hình quy trình |
| Chữ ký trên tài liệu | Danh sách dòng con của chứng từ | Tài liệu yêu cầu ký |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-001 | Hệ thống sử dụng quyền hệ thống để tính toán số lượng bản ghi liên quan cho cấu hình quy trình làm việc. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/workflow_config.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/he_thong_cntt/workflow_config.md](../../_tech/he_thong_cntt/workflow_config.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
