---
title: Tài liệu
linh_vuc: -
loai: chung_tu
model: document.document
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Tài liệu

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý tài liệu và mẫu tài liệu.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thiết lập mẫu tài liệu, tạo mới tài liệu, chuyển đổi trạng thái mật, xóa tài liệu và cập nhật hình ảnh đại diện.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Bản ghi nguồn lực, Xóa bản ghi, Regenerate Thumbnail, Chuyển sang tài liệu riêng tư, Chuyển sang tài liệu thông thường.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Documents, Documents Template

## Hỏi đáp nhanh

#### Tài liệu: Nhấn nút Regenerate Thumbnail thì hệ thống làm gì?
Cách hỏi khác: Nút tạo lại ảnh thu nhỏ làm gì; Cách cập nhật lại hình ảnh đại diện
Nhấn nút này để hệ thống cập nhật lại hình ảnh thu nhỏ cho tài liệu. Hệ thống cập nhật các trường Kiểm tra mã băm ảnh thu nhỏ, Trạng thái ảnh thu nhỏ, Lỗi ảnh thu nhỏ về giá trị False và thực thi quy trình tạo lại ảnh thu nhỏ.
Xem mục Cập nhật hình ảnh đại diện.

#### Tài liệu: Làm thế nào để chuyển tài liệu sang trạng thái mật?
Cách hỏi khác: Cách chuyển sang tài liệu mật; Cách đổi loại tài liệu sang mật
Nhấn nút Tài liệu mật để chuyển sang trạng thái mật. Hệ thống sẽ hiển thị thông báo xác nhận trước khi thực hiện thay đổi.
Xem mục Đảo loại tài liệu.

#### Tài liệu: Hệ thống có tự động thực hiện hành động nào khi có thay đổi dữ liệu không?
Cách hỏi khác: Các hành động tự động của hệ thống; Hệ thống tự động làm gì khi thay đổi
Hệ thống tự động gửi thông báo tin nhắn, lập lịch hoạt động, ghi nhật ký thay đổi khi xóa tài liệu và ghi nhật ký thay đổi khi khôi phục tài liệu.
Xem mục Tự động chạy và thông báo.

#### Tài liệu: Nhấn nút Xem mã QR thì hệ thống làm gì?
Cách hỏi khác: Cách xem mã QR; Nút Xem mã QR dùng để làm gì
Hệ thống hiển thị mã QR của tài liệu.
Xem mục Xem mã QR.

#### Tài liệu: Khi tạo mới tài liệu, hệ thống tự động xử lý những gì?
Cách hỏi khác: Quy trình tạo mới tài liệu; Hệ thống làm gì khi tạo mới
Hệ thống chuẩn bị các giá trị cho tệp đính kèm (tên, loại tệp và dữ liệu), tạo mới bản ghi tệp đính kèm và gán ID vào bản ghi Tài liệu. Hệ thống cũng cập nhật ảnh đại diện và gán ID bản ghi làm ID tham chiếu cho tệp đính kèm nếu tệp đó chưa liên kết với bản ghi nào khác.
Xem mục Tạo mới.

#### Tài liệu: Làm thế nào để xóa một tài liệu?
Cách hỏi khác: Cách xóa tài liệu?; Xóa tài liệu như thế nào?
Chọn tài liệu cần xóa và nhấn nút Xóa. Hệ thống sẽ hiển thị thông báo xác nhận trước khi thực hiện xóa dữ liệu. Xem mục Xóa tài liệu.

#### Tài liệu: Làm thế nào để cập nhật lại hình ảnh đại diện của tài liệu?
Cách hỏi khác: Cập nhật ảnh đại diện?; Làm mới thumbnail tài liệu?
Chọn tài liệu có Tệp đính kèm và nhấn nút Regenerate Thumbnail. Hệ thống sẽ cập nhật lại hình ảnh thu nhỏ cho tài liệu. Xem mục Cập nhật hình ảnh đại diện.

#### Tài liệu: Làm thế nào để xem mã QR của tài liệu?
Cách hỏi khác: Xem mã QR ở đâu?; Cách xem mã QR?
Chọn tài liệu bất kỳ và nhấn nút Xem mã QR. Hệ thống sẽ hiển thị mã QR của tài liệu. Xem mục Xem mã QR.

#### Tài liệu: Hệ thống có tự động tạo tệp đính kèm khi tạo mới tài liệu không?
Cách hỏi khác: Tự động tạo tệp đính kèm?; Tạo mới tài liệu có tự tạo tệp đính kèm không?
Có. Nếu dữ liệu có trường dữ liệu và chưa có liên kết tệp đính kèm, hệ thống sẽ chuẩn bị các giá trị cho tệp đính kèm bao gồm tên, loại tệp và dữ liệu, sau đó tạo mới bản ghi tệp đính kèm và gán ID vào bản ghi Tài liệu. Xem mục Tạo mới.

#### Tài liệu: Khi tạo hoặc chỉnh sửa tài liệu, hệ thống có ghi dữ liệu vào phân hệ nào khác không?
Cách hỏi khác: Liên kết với phân hệ nào?; Có ghi dữ liệu sang phân hệ khác không?
Khi tạo hoặc chỉnh sửa tài liệu, hệ thống tạo hoặc ghi dữ liệu vào Tệp đính kèm. Khi thực hiện hành động lưu trữ vào vị trí lưu trữ, hệ thống ghi dữ liệu vào Lịch sử vị trí lưu trữ tài liệu. Xem mục Liên kết phân hệ khác.

#### Tài liệu: Báo cáo Document Report QR Code lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo QR?; Báo cáo QR lấy từ đâu?
Báo cáo lấy dữ liệu từ tài liệu được chọn trong danh sách. Xem mục Document Report QR Code.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập menu Documents ‣ Master Data ‣ Documents Template để thiết lập mẫu tài liệu. Truy cập menu Documents để quản lý các tài liệu.

Các danh mục cần khai báo trước bao gồm:
* Tệp đính kèm
* Thư mục
* Chủ sở hữu
* Công ty
* Đã khóa bởi
* Tài liệu được nhóm
* Yêu cầu hoạt động
* Thư mục ảo
* Thư mục trước khi xóa
* Vị trí lưu trữ gốc
* Vị trí lưu trữ
* Nhiệt độ. Khu vực lưu trữ
* Phụ trách lưu trữ
* Người giữ
* Công văn
* Loại công văn

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

### Quy trình xử lý Tài liệu

Người dùng có thể thực hiện các thao tác sau với Tài liệu:

1. Mở bản ghi nguồn lực: Thực hiện khi không có ID nguồn lực và Mô hình nguồn lực thuộc [sai, Tài liệu].
2. Xóa bản ghi: Thực hiện khi không có ID nguồn lực hoặc Mô hình nguồn lực thuộc [sai, Tài liệu]. Hệ thống yêu cầu xác nhận trước khi thực hiện.
3. Chuyển sang Tài liệu mật: Thực hiện khi tài liệu đang ở trạng thái Tài liệu mật. Hệ thống yêu cầu xác nhận trước khi thực hiện.
4. Chuyển sang Tài liệu thường: Thực hiện khi tài liệu không phải là Tài liệu mật. Hệ thống yêu cầu xác nhận trước khi thực hiện.
5. Tạo lại ảnh thu nhỏ (Regenerate Thumbnail): Thực hiện khi không có Tệp đính kèm.
6. Xem mã QR: Thực hiện bất cứ lúc nào.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Mở bản ghi nguồn lực | - | không ID nguồn lực và Mô hình nguồn lực thuộc [sai, Tài liệu] |
| - | - | Xóa bản ghi | - | không ID nguồn lực hoặc Mô hình nguồn lực thuộc [sai, Tài liệu] |
| Tài liệu mật | - | Chuyển sang Tài liệu mật | - | - |
| Không Tài liệu mật | - | Chuyển sang Tài liệu thường | - | - |
| - | - | Regenerate Thumbnail | - | không Tệp đính kèm |
| - | - | Xem mã QR | - | luôn |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Documents hoặc Documents Template.
2. Nhấn nút tạo mới để bắt đầu thiết lập tài liệu.
3. Nhập các thông tin bắt buộc gồm Tên, Thư mục và Chủ sở hữu.
4. Hệ thống hiển thị thông báo xác nhận khi thực hiện các thao tác thay đổi trạng thái hoặc xóa dữ liệu.

### Đảo loại tài liệu
1. Chọn tài liệu cần thay đổi.
2. Nhấn nút Tài liệu mật để chuyển sang trạng thái mật.
3. Nhấn nút Tài liệu thường để chuyển về trạng thái bình thường.
4. Hệ thống hiển thị thông báo xác nhận trước khi thực hiện thay đổi.

### Xóa tài liệu
1. Chọn tài liệu cần xóa.
2. Nhấn nút Xóa.
3. Hệ thống hiển thị thông báo xác nhận trước khi thực hiện xóa dữ liệu.

### Cập nhật hình ảnh đại diện
1. Chọn tài liệu có Tệp đính kèm.
2. Nhấn nút Regenerate Thumbnail.
3. Hệ thống cập nhật lại hình ảnh thu nhỏ cho tài liệu.

### Xem mã QR
1. Chọn tài liệu bất kỳ.
2. Nhấn nút Xem mã QR.
3. Hệ thống hiển thị mã QR của tài liệu.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xóa bản ghi tài liệu không có ID nguồn lực

Người dùng thực hiện xóa một bản ghi tài liệu khi bản ghi này không có ID nguồn lực hoặc Mô hình nguồn lực thuộc loại Tài liệu.

1. Người dùng nhấn nút Xóa bản ghi.
2. Hệ thống hiển thị thông báo xác nhận "Do you really want to unlink this record?".
3. Người dùng xác nhận xóa.
4. Hệ thống thực hiện xóa bản ghi.

Kết quả:
- Bản ghi bị xóa khỏi hệ thống.
- Hệ thống không sinh chứng từ mới.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản tạo lại ảnh thu nhỏ khi không có Tệp đính kèm

Người dùng thực hiện tạo lại ảnh thu nhỏ cho một tài liệu hiện chưa có Tệp đính kèm.

1. Người dùng nhấn nút Regenerate Thumbnail.
2. Hệ thống tự động cập nhật các trường sau về giá trị False:
   - Kiểm tra mã băm ảnh thu nhỏ
   - Trạng thái ảnh thu nhỏ
   - Lỗi ảnh thu nhỏ
3. Hệ thống thực thi quy trình tạo lại ảnh thu nhỏ.

Kết quả:
- Các trường Kiểm tra mã băm ảnh thu nhỏ, Trạng thái ảnh thu nhỏ, Lỗi ảnh thu nhỏ được cập nhật.
- Hệ thống không sinh chứng từ mới.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
- Hệ thống ghi lại lịch sử vào Chatter.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (82 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tệp đính kèm | Attachment | Liên kết với một tệp đính kèm cụ thể. | Tùy chỉnh Xboss |
| Mô hình nguồn lực | Res Model | Xác định mô hình dữ liệu nguồn của tài liệu. | Tùy chỉnh Xboss |
| ID nguồn lực | Res Id | Xác định ID của bản ghi nguồn. | Tùy chỉnh Xboss |
| Kiểu MIME | Mimetype | Xác định định dạng tệp tin. | Tùy chỉnh Xboss |
| Có thể xem với kiểu PDF | Previewable With Pdf | Xác định khả năng xem trước bằng định dạng PDF. | Tùy chỉnh Xboss |
| Nội dung tệp tin (base64) | Datas | Lưu trữ nội dung tệp tin. | Tùy chỉnh Xboss |
| Checksum/SHA1 | Checksum/SHA1 | Xác định mã kiểm tra toàn vẹn của tệp. | Tùy chỉnh Xboss |
| Nội dung được lập chỉ mục | Indexed Content | Lưu trữ nội dung để phục vụ tìm kiếm. | Tùy chỉnh Xboss |
| Tên | Name | Tên của tệp tin hoặc thư mục. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả chi tiết về tài liệu. | Tùy chỉnh Xboss |
| Kiểu | Type | Phân loại loại tài liệu hoặc thư mục. | Tùy chỉnh Xboss |
| Thư mục | Workspace | Liên kết với thư mục lưu trữ. | Tùy chỉnh Xboss |
| Thẻ | Tags | Gán các thẻ phân loại cho tài liệu. | Tùy chỉnh Xboss |
| Hành động | Actions | Liên kết với các hành động cho tài liệu. | Tùy chỉnh Xboss |
| Chủ sở hữu | Owner | Xác định chủ sở hữu của tài liệu. | Tùy chỉnh Xboss |
| Đường dẫn | URL | Đường dẫn truy cập tài liệu. | Tùy chỉnh Xboss |
| Công ty | Company | Liên kết với công ty quản lý. | Tùy chỉnh Xboss |
| Người dùng ưa thích | Favorited Users | Danh sách người dùng yêu thích. | Tùy chỉnh Xboss |
| Is Favorited | Is Favorited | Xác định trạng thái yêu thích. | Tùy chỉnh Xboss |
| Hoạt động | Active | Xác định trạng thái hoạt động của tài liệu. | Tùy chỉnh Xboss |
| ID của Video Youtube | Youtube Video ID | ID của video trên Youtube. | Tùy chỉnh Xboss |
| Đã khóa bởi | Locked by | Xác định người dùng đã khóa tài liệu. | Tùy chỉnh Xboss |
| Tệp đính kèm | Attachments | Danh sách các tệp đính kèm. | Tùy chỉnh Xboss |
| Tất cả các tệp đính kèm (bao gồm cả thùng rác) | All Attachments (include trashed) | Danh sách tất cả tệp đính kèm bao gồm cả thùng rác. | Tùy chỉnh Xboss |
| Nguồn | Source Ids | Liên kết với các nguồn tài liệu. | Tùy chỉnh Xboss |
| Tài liệu được nhóm | Grouped Document | Liên kết với tài liệu được nhóm. | Tùy chỉnh Xboss |
| Nhật ký hoạt động | Active logs | Danh sách nhật ký hoạt động của tài liệu. | Tùy chỉnh Xboss |
| Số lần tải xuống | Count Download | Số lần tài liệu được tải xuống. | Tùy chỉnh Xboss |
| Tất cả chia sẻ | All Sharing | Danh sách các bản chia sẻ tài liệu. | Tùy chỉnh Xboss |
| Mẫu | Template | Xác định tài liệu có phải là mẫu hay không. | Tùy chỉnh Xboss |
| Mã | Code | Mã định danh của tài liệu. | Tùy chỉnh Xboss |
| Yêu cầu hoạt động | Request Activity Id | Liên kết với yêu cầu hoạt động. | Tùy chỉnh Xboss |
| Tài liệu cho phiên bản | Documents for version | Danh sách các phiên bản tài liệu. | Tùy chỉnh Xboss |
| Là thư mục ảo | Is illusion folder | Xác định tài liệu là thư mục ảo. | Tùy chỉnh Xboss |
| Thư mục ảo | Illusion folder | Liên kết với thư mục ảo. | Tùy chỉnh Xboss |
| Là thư mục ảo có hoạt động | Is illusion folder active | Xác định trạng thái hoạt động của thư mục ảo. | Tùy chỉnh Xboss |
| Phạm vi ngày yêu cầu | Request Date Range | Xác định phạm vi ngày yêu cầu. | Tùy chỉnh Xboss |
| Số lượng tài liệu | Document Count | Số lượng tài liệu hiện có. | Tùy chỉnh Xboss |
| Số kích thước tệp | Count File Size | Tổng kích thước của các tệp. | Tùy chỉnh Xboss |
| Thư mục trước khi xóa | Previous Workspace Before Trash Id | Lưu trữ thư mục trước khi xóa. | Tùy chỉnh Xboss |
| Dung lượng Tệp | File Size | Dung lượng của tệp tin đính kèm. | Tùy chỉnh Xboss |
| Đội/Nhóm có thể sửa | Writable Teams | Các đội nhóm có quyền chỉnh sửa tài liệu. | Tùy chỉnh Xboss |
| Đội/Nhóm có thể đọc | Readable Teams | Các đội nhóm có quyền xem tài liệu. | Tùy chỉnh Xboss |
| Chỉ Đội/Nhóm được sở hữu tài liệu | Teams Own Document Only | Các đội nhóm sở hữu và có quyền chỉnh sửa tài liệu. | Tùy chỉnh Xboss |
| Tất cả các nhóm có thể đọc | All Readable Teams | - | Tùy chỉnh Xboss |
| Người dùng có thể sửa | Writable Users | Các người dùng có quyền chỉnh sửa tài liệu. | Tùy chỉnh Xboss |
| Người dùng có thể đọc | Readable users | Các người dùng có quyền xem tài liệu. | Tùy chỉnh Xboss |
| Chỉ người dùng có thể  là chủ sở hữu tài liệu | Users Own Document Only | Các người dùng sở hữu và có quyền chỉnh sửa tài liệu. | Tùy chỉnh Xboss |
| Tất cả người dùng có thể đọc | All Readable Users | - | Tùy chỉnh Xboss |
| Nhóm có thể sửa | Writable Groups | Các nhóm quyền có quyền chỉnh sửa tài liệu. | Tùy chỉnh Xboss |
| Nhóm quyền Đọc | Readable Groups | Các nhóm quyền có quyền xem tài liệu. | Tùy chỉnh Xboss |
| Nhóm quyền Tài liệu của mình | Groups Own Document Only | Các nhóm quyền sở hữu và có quyền chỉnh sửa tài liệu. | Tùy chỉnh Xboss |
| Tất cả nhóm có thể đọc | All Readable Groups | - | Tùy chỉnh Xboss |
| Có thể chỉnh sửa | Can Edit | Xác định quyền chỉnh sửa của người dùng. | Tùy chỉnh Xboss |
| Chỉ xem dữ liệu | Can Read Data | Xác định quyền chỉ xem dữ liệu. | Tùy chỉnh Xboss |
| Tài liệu mật | Is Private | Đánh dấu tài liệu là riêng tư. | Tùy chỉnh Xboss |
| Truy cập người dùng | Users Access | Danh sách quyền truy cập của người dùng. | Tùy chỉnh Xboss |
| Đội nhóm truy cập | Teams Access | Danh sách quyền truy cập của đội nhóm. | Tùy chỉnh Xboss |
| Thuộc tính | Properties | Workspace Properties | Tùy chỉnh Xboss |
| Workspace Properties | Workspace Properties | - | Tùy chỉnh Xboss |
| Loại lưu trữ | Storage Type | Chọn loại hình thức lưu trữ. | Tùy chỉnh Xboss |
| Thời hạn lưu trữ (năm) | Storage Term (year) | Thời hạn lưu trữ tính bằng năm. | Tùy chỉnh Xboss |
| Tình trạng lưu trữ | Storage status | Trạng thái hiện tại của việc lưu trữ. | Tùy chỉnh Xboss |
| Vị trí lưu trữ gốc | Root storage location | Vị trí lưu trữ gốc ban đầu. | Tùy chỉnh Xboss |
| Vị trí lưu trữ | Storage Location | Vị trí lưu trữ hiện tại. | Tùy chỉnh Xboss |
| Nhiệt độ. Khu vực lưu trữ | Temp. Storage Location | Khu vực lưu trữ theo nhiệt độ. | Tùy chỉnh Xboss |
| Lịch sử lưu trữ | Location History | Lịch sử các vị trí lưu trữ. | Tùy chỉnh Xboss |
| Phụ trách lưu trữ | Storage Owner | Người chịu trách nhiệm quản lý lưu trữ. | Tùy chỉnh Xboss |
| Người giữ | Holder | Người đang giữ tài liệu. | Tùy chỉnh Xboss |
| Trạng thái điều chuyển | Transfer State | Trạng thái của quá trình điều chuyển. | Tùy chỉnh Xboss |
| Dòng điều chuyển | Transfer Line Ids | Danh sách các dòng điều chuyển. | Tùy chỉnh Xboss |
| Ngày hiệu lực | Expiry Date | Ngày hết hạn của tài liệu. | Tùy chỉnh Xboss |
| Thumbnail | Thumbnail | Hình ảnh thu nhỏ của tài liệu. | Tùy chỉnh Xboss |
| Thumbnail Source Checksum | Thumbnail Source Checksum | Checksum của tệp gốc khi tạo ảnh thu nhỏ. | Tùy chỉnh Xboss |
| Thumbnail Status | Thumbnail Status | Trạng thái của ảnh thu nhỏ. | Tùy chỉnh Xboss |
| Thumbnail Error | Thumbnail Error | Thông báo lỗi khi tạo ảnh thu nhỏ. | Tùy chỉnh Xboss |
| Chứng từ/ tài liệu yêu cầu | Requirement Documents | Các chứng từ hoặc tài liệu yêu cầu. | Tùy chỉnh Xboss |
| Công văn | Office Documentary Id | Liên kết đến công văn. | Tùy chỉnh Xboss |
| Loại công văn | Document Type | Phân loại loại công văn. | Tùy chỉnh Xboss |
| Số lượng bản sao | Number Of Copy | Số lượng bản sao của tài liệu. | Tùy chỉnh Xboss |
| Tóm tắt | Summary | Dùng để tóm tắt nội dung. | Tùy chỉnh Xboss |
| Số trang | Number Of Page | Dùng để ghi nhận số trang của tài liệu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tệp đính kèm | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Mô hình nguồn lực | Tự lấy | lấy từ Tệp đính kèm | - | Luôn sửa được |
| ID nguồn lực | Tự lấy | lấy từ Tệp đính kèm | - | Luôn sửa được |
| Kiểu MIME | Tự lấy | lấy từ Tệp đính kèm | - | Luôn sửa được |
| Có thể xem với kiểu PDF | Tự tính | tự tính từ Kiểu MIME | - | Luôn sửa được |
| Nội dung tệp tin (base64) | Tự lấy | lấy từ Tệp đính kèm | - | Luôn sửa được |
| Checksum/SHA1 | Tự lấy | lấy từ Tệp đính kèm | - | Luôn sửa được |
| Nội dung được lập chỉ mục | Tự lấy | lấy từ Tệp đính kèm | - | Luôn sửa được |
| Tên | Tự lấy | lấy từ Tệp đính kèm | Luôn bắt buộc | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Kiểu | Tự tính | tự tính từ Đường dẫn, Là thư mục ảo (có lưu) | - | Luôn sửa được |
| Thư mục | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Hành động | Tự tính | tự tính | - | Luôn sửa được |
| Chủ sở hữu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Đường dẫn | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Thư mục | - | Luôn sửa được |
| Người dùng ưa thích | Người dùng nhập | - | - | Luôn sửa được |
| Is Favorited | Tự tính | tự tính từ Người dùng ưa thích, Uid | - | Luôn sửa được |
| Hoạt động | Người dùng nhập | mặc định True; mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| ID của Video Youtube | Tự tính | tự tính từ Kiểu, Đường dẫn | - | Luôn sửa được |
| Đã khóa bởi | Người dùng nhập | - | - | Luôn sửa được |
| Tệp đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Tất cả các tệp đính kèm (bao gồm cả thùng rác) | Người dùng nhập | - | - | Luôn sửa được |
| Nguồn | Người dùng nhập | - | - | Luôn sửa được |
| Tài liệu được nhóm | Người dùng nhập | - | - | Luôn sửa được |
| Nhật ký hoạt động | Người dùng nhập | - | - | Luôn sửa được |
| Số lần tải xuống | Tự tính | tự tính từ Nhật ký hoạt động | - | Luôn sửa được |
| Tất cả chia sẻ | Hệ thống điền | - | - | Không sửa tay |
| Mẫu | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Mã | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu hoạt động | Người dùng nhập | - | - | Luôn sửa được |
| Tài liệu cho phiên bản | Người dùng nhập | - | - | Luôn sửa được |
| Là thư mục ảo | Người dùng nhập | - | - | Luôn sửa được |
| Thư mục ảo | Người dùng nhập | - | - | Luôn sửa được |
| Là thư mục ảo có hoạt động | Tự lấy | lấy từ Thư mục ảo | - | Không sửa tay (tự tính hoặc tự lấy) |
| Phạm vi ngày yêu cầu | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng tài liệu | Tự lấy | lấy từ Thư mục ảo | - | Luôn sửa được |
| Số kích thước tệp | Tự lấy | lấy từ Thư mục ảo | - | Luôn sửa được |
| Thư mục trước khi xóa | Người dùng nhập | - | - | Luôn sửa được |
| Dung lượng Tệp | Tự tính | tự tính từ Tệp đính kèm | - | Luôn sửa được |
| Đội/Nhóm có thể sửa | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Đội/Nhóm có thể đọc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Chỉ Đội/Nhóm được sở hữu tài liệu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tất cả các nhóm có thể đọc | Tự tính | tự tính từ Đội/Nhóm có thể sửa, Đội/Nhóm có thể đọc, Chỉ Đội/Nhóm được sở hữu tài liệu (có lưu) | - | Luôn sửa được |
| Người dùng có thể sửa | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Người dùng có thể đọc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Chỉ người dùng có thể  là chủ sở hữu tài liệu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tất cả người dùng có thể đọc | Tự tính | tự tính từ Người dùng có thể sửa, Người dùng có thể đọc, Chỉ người dùng có thể  là chủ sở hữu tài liệu (có lưu) | - | Luôn sửa được |
| Nhóm có thể sửa | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Nhóm quyền Đọc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Nhóm quyền Tài liệu của mình | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tất cả nhóm có thể đọc | Tự tính | tự tính từ Nhóm có thể sửa, Nhóm quyền Đọc, Nhóm quyền Tài liệu của mình (có lưu) | - | Luôn sửa được |
| Có thể chỉnh sửa | Tự tính | tự tính từ Uid, Thư mục, Thư mục ảo, Là thư mục ảo | - | Luôn sửa được |
| Chỉ xem dữ liệu | Tự tính | tự tính từ Uid, Thư mục ảo, Tệp đính kèm | - | Luôn sửa được |
| Tài liệu mật | Tự tính | tự tính từ Thư mục (có lưu) | - | Luôn sửa được |
| Truy cập người dùng | Người dùng nhập | - | - | Luôn sửa được |
| Đội nhóm truy cập | Người dùng nhập | - | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Workspace Properties | Tự tính | tự tính | - | Luôn sửa được |
| Loại lưu trữ | Tự tính | tự tính từ Vị trí lưu trữ, Nhiệt độ. Khu vực lưu trữ (có lưu) | - | Luôn sửa được |
| Thời hạn lưu trữ (năm) | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Tình trạng lưu trữ | Người dùng nhập | mặc định Không có khai báo lưu kho | - | Luôn sửa được |
| Vị trí lưu trữ gốc | Tự tính | tự tính từ Lịch sử lưu trữ (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Vị trí lưu trữ | Tự tính | tự tính từ Lịch sử lưu trữ (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Nhiệt độ. Khu vực lưu trữ | Người dùng nhập | - | - | Luôn sửa được |
| Lịch sử lưu trữ | Hệ thống điền | - | - | Không sửa tay |
| Phụ trách lưu trữ | Hệ thống điền | - | - | Không sửa tay |
| Người giữ | Hệ thống điền | - | - | Không sửa tay |
| Trạng thái điều chuyển | Tự tính | tự tính từ Dòng điều chuyển (có lưu) | - | Luôn sửa được |
| Dòng điều chuyển | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực | Người dùng nhập | - | - | Luôn sửa được |
| Thumbnail | Người dùng nhập | - | - | Luôn sửa được |
| Thumbnail Source Checksum | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Thumbnail Status | Người dùng nhập | - | - | Luôn sửa được |
| Thumbnail Error | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Chứng từ/ tài liệu yêu cầu | Người dùng nhập | - | - | Luôn sửa được |
| Công văn | Người dùng nhập | - | - | Luôn sửa được |
| Loại công văn | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng bản sao | Người dùng nhập | - | - | Luôn sửa được |
| Tóm tắt | Người dùng nhập | - | - | Luôn sửa được |
| Số trang | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Kiểu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đường dẫn | Đường dẫn đến tài liệu |
| Tệp tin | Tệp tin lưu trữ |
| Nhóm | Nhóm tài liệu |
| Yêu cầu mới | Yêu cầu mới |
| Thư mục | Thư mục lưu trữ |

Giá trị của Tình trạng lưu trữ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không có khai báo lưu kho | - |
| Trong kho lưu trữ | Trong kho lưu trữ |
| Cho mượn | - |

Giá trị của Trạng thái điều chuyển:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Nháp |
| Bàn giao/Điều chuyển | - |
| Dự thảo cho mượn | - |
| Cho mượn | Cho mượn |
| Tiêu hủy | Tiêu hủy |

Giá trị của Thumbnail Status:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| OK | Thumbnail đã được tạo |
| Unsupported | Không hỗ trợ |
| Failed | Đã lỗi |

## Giá trị tự động điền

Lúc tạo mới:
- Chủ sở hữu: mặc định tính lúc tạo mới [Code]
- Hoạt động: mặc định True; mặc định theo màn hình hoặc nút mở chứng từ
- Đội/Nhóm có thể sửa: mặc định tính lúc tạo mới [Code]
- Đội/Nhóm có thể đọc: mặc định tính lúc tạo mới [Code]
- Chỉ Đội/Nhóm được sở hữu tài liệu: mặc định tính lúc tạo mới [Code]
- Người dùng có thể sửa: mặc định tính lúc tạo mới [Code]
- Người dùng có thể đọc: mặc định tính lúc tạo mới [Code]
- Chỉ người dùng có thể  là chủ sở hữu tài liệu: mặc định tính lúc tạo mới [Code]
- Nhóm có thể sửa: mặc định tính lúc tạo mới [Code]
- Nhóm quyền Đọc: mặc định tính lúc tạo mới [Code]
- Nhóm quyền Tài liệu của mình: mặc định tính lúc tạo mới [Code]
- Thời hạn lưu trữ (năm): mặc định 0
- Tình trạng lưu trữ: mặc định Không có khai báo lưu kho
- Mẫu: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tệp đính kèm (gán thêm khi lưu mới), Kiểu, Tất cả các nhóm có thể đọc, Tất cả người dùng có thể đọc, Tất cả nhóm có thể đọc, Tài liệu mật, Loại lưu trữ, Vị trí lưu trữ gốc, Vị trí lưu trữ, Trạng thái điều chuyển

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| open_resource_record | ẩn khi không ID nguồn lực và Mô hình nguồn lực thuộc [sai, document.document] | - | Tùy chỉnh Xboss | có |
| action_unlink_record | ẩn khi không ID nguồn lực hoặc Mô hình nguồn lực thuộc [sai, document.document] | - | Tùy chỉnh Xboss | có |
| action_put_to_private_document | ẩn khi Tài liệu mật | - | Tùy chỉnh Xboss | có |
| action_put_to_normal_document | ẩn khi không Tài liệu mật | - | Tùy chỉnh Xboss | có |
| Regenerate Thumbnail | ẩn khi không Tệp đính kèm | - | Tùy chỉnh Xboss | có |
| action_view_hash_qr_code | luôn hiện | - | - | có |

- Kích hoạt: nút Bản ghi nguồn lực trên Tài liệu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: ID nguồn lực và Mô hình nguồn lực phải có giá trị.
- Các bước xử lý:
  1. Hệ thống kiểm tra loại bản ghi.
  2. Nếu là loại URL, hệ thống mở đường dẫn trong tab mới.
  3. Nếu không phải loại URL, hệ thống mở giao diện biểu mẫu của bản ghi hiện tại.
  4. Nếu bản ghi thuộc loại tài liệu văn phòng, hệ thống thiết lập chế độ chỉ đọc và vô hiệu hóa các thao tác tạo mới, chỉnh sửa, xóa.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở bản ghi nguồn lực; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xóa bản ghi trên Tài liệu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: không có ID nguồn lực hoặc Mô hình nguồn lực thuộc [sai, Tài liệu]. Thiếu thì hệ thống báo "Do you really want to unlink this record?"
- Các bước xử lý:
  1. Hệ thống gọi chức năng xóa bản ghi của Tài liệu
- Dữ liệu tự lấy: không có
- Kết quả: xóa bản ghi; không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Regenerate Thumbnail trên Tài liệu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: không Tệp đính kèm
- Các bước xử lý:
  1. Hệ thống cập nhật các trường: Kiểm tra mã băm ảnh thu nhỏ, Trạng thái ảnh thu nhỏ, Lỗi ảnh thu nhỏ về giá trị False
  2. Hệ thống thực thi quy trình tạo lại ảnh thu nhỏ
- Dữ liệu tự lấy: không có
- Kết quả: cập nhật các trường Kiểm tra mã băm ảnh thu nhỏ, Trạng thái ảnh thu nhỏ, Lỗi ảnh thu nhỏ; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Chuyển sang tài liệu riêng tư trên Tài liệu mật
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trường Riêng tư thành True
  2. Hệ thống cập nhật các trường Tất cả các tệp đính kèm (bao gồm cả thùng rác), Tệp đính kèm, ID nguồn lực, Mô hình nguồn lực
  3. Hệ thống cập nhật danh sách tất cả các tệp đính kèm liên quan
  4. Hệ thống làm mới ảnh thu nhỏ nếu có thay đổi về tệp đính kèm
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Riêng tư đổi giá trị; chưa xác định [?]
- Tác động phụ: ghi chatter; làm mới ảnh thu nhỏ
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Tài liệu chưa có thuộc tính riêng tư -> nhấn nút Chuyển sang tài liệu riêng tư -> Tài liệu được đánh dấu là riêng tư.

- Kích hoạt: nút Chuyển sang tài liệu thông thường trên Tài liệu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Tài liệu không ở trạng thái Tài liệu mật.
- Các bước xử lý:
  1. Hệ thống cập nhật trường là_private thành False.
  2. Hệ thống cập nhật các trường: Tất cả các tệp đính kèm (bao gồm cả thùng rác), Tệp đính kèm, ID nguồn lực, Mô hình nguồn lực.
  3. Hệ thống cập nhật lại các tệp đính kèm và quản lý phiên bản của chúng.
  4. Hệ thống cập nhật lại ảnh thu nhỏ (thumbnails) nếu có thay đổi về tệp đính kèm.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường là_private đổi giá trị; Tài liệu ở trạng thái hiện tại; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; cập nhật lại ảnh thu nhỏ
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Kiểm tra nếu tài liệu có liên kết với các tài liệu yêu cầu và có đánh dấu là bắt buộc, hệ thống báo "You cannot delete this file because it is required by a requirement document."
  2. Kiểm tra nếu không có ngữ cảnh đồng bộ hóa ảo giác, hệ thống thực hiện xóa thư mục ảo giác liên quan.
  3. Thực hiện xóa tài liệu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: tài liệu bị xóa; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: người dùng có quyền đọc, ghi và tạo trên Tài liệu. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu dữ liệu có trường dữ liệu và chưa có liên kết tệp đính kèm, hệ thống sẽ chuẩn bị các giá trị cho tệp đính kèm bao gồm tên, loại tệp và dữ liệu.
  2. Hệ thống tạo mới bản ghi tệp đính kèm.
  3. Hệ thống gán ID của tệp đính kèm vừa tạo vào bản ghi Tài liệu.
  4. Hệ thống loại bỏ trường dữ liệu và loại tệp khỏi dữ liệu đầu vào để tối ưu hóa quá trình tạo.
  5. Hệ thống kiểm tra ID không gian làm việc trong dữ liệu đầu vào, nếu có, hệ thống sẽ lấy dữ liệu quyền truy cập từ không gian làm việc đó và cập nhật vào bản ghi.
  6. Hệ thống thực hiện tạo bản ghi Tài liệu.
  7. Hệ thống cập nhật ảnh đại diện cho bản ghi.
  8. Hệ thống kiểm tra nếu tệp đính kèm không liên kết với bản ghi nào khác, hệ thống sẽ gán ID của bản ghi Tài liệu làm ID tham chiếu cho tệp đính kèm.
- Dữ liệu tự lấy: không có
- Kết quả: sinh bản ghi Tài liệu ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện ghi đè thao tác Lưu thay đổi.
  2. Hệ thống cập nhật các trường: Tất cả các tệp đính kèm (bao gồm cả thùng rác), Tệp đính kèm, ID nguồn lực, Mô hình nguồn lực.
  3. Hệ thống thực hiện ghi đè thao tác Lưu thay đổi (gọi hàm cha).
  4. Nếu có thay đổi về trường Tệp đính kèm, hệ thống thực hiện làm mới ảnh thu nhỏ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; sinh chứng từ ở trạng thái chưa xác định [?]
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Tất cả chia sẻ | Không sửa tay |
| Là thư mục ảo có hoạt động | Không sửa tay (tự tính hoặc tự lấy) |
| Vị trí lưu trữ gốc | Không sửa tay (tự tính hoặc tự lấy) |
| Vị trí lưu trữ | Không sửa tay (tự tính hoặc tự lấy) |
| Lịch sử lưu trữ | Không sửa tay |
| Phụ trách lưu trữ | Không sửa tay |
| Người giữ | Không sửa tay |
| Thumbnail Source Checksum | Khóa khi luôn khóa trên một số màn hình |
| Thumbnail Error | Khóa khi luôn khóa trên một số màn hình |

Chi tiết thêm/xóa:
- Hệ thống kiểm tra tính duy nhất của tên khi thực hiện thao tác.
- Việc xóa tài liệu bị hạn chế nếu tài liệu đó đang được liên kết với một tài liệu yêu cầu và có đánh dấu là bắt buộc.

Xóa chứng từ:
- Tài liệu không thể xóa nếu đang được sử dụng bởi một tài liệu yêu cầu có thuộc tính bắt buộc.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [UI]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ (Cron).

Hệ thống thực hiện các hành động tự động sau:

Cấp quyền truy cập
Hệ thống kiểm tra nếu tài liệu chưa có Thư mục ảo. Nếu thỏa mãn điều kiện, hệ thống thực hiện cấp quyền truy cập.

Hiển thị tài liệu
Hệ thống lọc và hiển thị các tài liệu dựa trên các điều kiện:
- Tài liệu đang hoạt động và không phải là Thư mục ảo.
- Tài liệu không hoạt động và là Thư mục ảo đang hoạt động.

Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau trên chứng từ:
- Tên
- Thư mục
- Thẻ
- Chủ sở hữu
- Đường dẫn
- Mã
- Tài liệu mật

Tác động phụ
Hệ thống tự động thực hiện các hành động sau khi có sự thay đổi dữ liệu:
- Gửi thông báo tin nhắn.
- Lập lịch hoạt động.
- Ghi nhật ký thay đổi khi xóa tài liệu.
- Ghi nhật ký thay đổi khi khôi phục tài liệu.

## Liên kết phân hệ khác

Mức tin cậy: [?]

Khi tạo hoặc chỉnh sửa tài liệu, hệ thống tạo hoặc ghi dữ liệu vào Tệp đính kèm.
Khi thực hiện hành động lưu trữ vào vị trí lưu trữ, hệ thống ghi dữ liệu vào Lịch sử vị trí lưu trữ tài liệu.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Document Report QR Code

Vị trí mở báo cáo
Người dùng mở báo cáo từ danh sách tài liệu.

Quyền xem
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ tài liệu được chọn trong danh sách.

Định dạng và khổ giấy
Chưa xác định [?].

Gộp bản ghi
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| document manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; nếu người dùng thuộc nhiều nhóm, quyền sẽ được gộp lại. Quy tắc lọc bản ghi áp dụng cho mọi người phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống hỗ trợ đa công ty với trường Công ty trên mẫu dữ liệu và quy tắc lọc theo công ty đang chọn. Các trường, nút và menu sẽ bị ẩn dựa trên nhóm người dùng. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò Quản trị viên tài liệu có quyền đọc, ghi, tạo và xóa bản ghi. Vai trò Người dùng lưu trữ có quyền đọc, ghi và tạo bản ghi. Vai trò Người dùng xem nhóm chỉ có quyền đọc. Vai trò Người dùng nội bộ có quyền đọc, ghi, tạo và xóa bản ghi. Vai trò Người dùng riêng tư chỉ có quyền đọc.

> **Lưu ý:** Các quyền cụ thể cho vai trò khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Nhật ký hoạt động | Danh sách dòng con của chứng từ | Nhật ký tài liệu |
| Tài liệu cho phiên bản | Danh sách dòng con của chứng từ | Tệp đính kèm |
| Truy cập người dùng | Danh sách dòng con của chứng từ | Quyền truy cập của người dùng tài liệu |
| Đội nhóm truy cập | Danh sách dòng con của chứng từ | document.team.access |
| Lịch sử lưu trữ | Danh sách dòng con của chứng từ | Lịch sử vị trí lưu trữ tài liệu |
| Dòng điều chuyển | Danh sách dòng con của chứng từ | Dòng chuyển tài liệu |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-026 | Hệ thống sử dụng tham chiếu cứng đến một giao diện cụ thể để hiển thị quyền truy cập của tài liệu. | Việc sử dụng tham chiếu cứng có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình giao diện. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_document.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế để mở ra một giao diện chuyên biệt cho việc quản lý quyền truy cập. |
| HT-HC-027 | Hệ thống sử dụng tham chiếu cứng đến hành động của trình thuật sĩ để mở cửa sổ thiết lập vị trí lưu trữ vật lý cho tài liệu. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_document.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là chủ đích của hệ thống. |
| HT-HC-028 | Hệ thống sử dụng quyền hệ thống để lấy danh sách các tệp đính kèm có quyền truy cập nhằm cải thiện hiệu suất. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu của người dùng khác nhằm mục đích kiểm tra quyền truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_document.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-029 | Hệ thống sử dụng quyền hệ thống để lấy thông tin tên, mã và thư mục làm việc của chứng từ để tạo dữ liệu mã QR. | Hệ thống lấy dữ liệu từ chứng từ khi người dùng có quyền hạn hạn chế. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_document.md#chuỗi-hàm-và-ghi-đè) | Giuyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/document_document.md](../../_tech/hanh_chinh/document_document.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
