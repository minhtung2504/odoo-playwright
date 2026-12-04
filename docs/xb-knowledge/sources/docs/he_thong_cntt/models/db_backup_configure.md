---
title: db.backup.configure
linh_vuc: -
loai: chung_tu
model: db.backup.configure
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# db.backup.configure

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cấu hình sao lưu cơ sở dữ liệu
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Lấy mã xác thực cho các dịch vụ lưu trữ và kiểm tra kết nối cho các loại đích sao lưu khác nhau
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Lấy mã xác thực Dropbox, Lấy mã xác thực Google Drive, Lấy mã xác thực OneDrive và Test Connection
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Backup Destination khi thiếu thư viện hoặc Database Name và Master Password không hợp lệ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### db.backup.configure: Cấu hình sao lưu cơ sở dữ liệu: Làm thế nào để lấy mã xác thực cho OneDrive?
Cách hỏi khác: Lấy mã xác thực OneDrive; Kết nối OneDrive
Hệ thống lấy URL cơ sở từ cấu hình web.base.url và ID của hành động cấu hình sao lưu cơ sở dữ liệu. Hệ thống chuẩn bị các tham số xác thực bao gồm: Loại phản hồi là code, Mã định danh khách hàng lấy từ trường Khóa khách hàng OneDrive, Trạng thái chứa ID cấu hình và URL quay trở lại, Phạm vi lấy từ cấu hình phạm vi OneDrive, URL chuyển hướng là URL cơ sở kết hợp với đường dẫn xác thực OneDrive, Yêu cầu là đồng ý và Loại truy cập là ngoại tuyến. Hệ thống kết hợp URL ủy quyền của Microsoft với các tham số đã mã hóa và điều hướng người dùng đến trang xác thực của Microsoft. Xem mục nút Lấy mã xác thực OneDrive.

#### db.backup.configure: Cấu hình sao lưu cơ sở dữ liệu: Tại sao không thể kiểm tra kết nối khi Backup Destination là FTP hoặc SFTP?
Cách hỏi khác: Lỗi Test Connection FTP/SFTP; Tại sao không kết nối được FTP
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### db.backup.configure: Cấu hình sao lưu cơ sở dữ liệu: Hệ thống làm gì khi nhấn nút Test Connection cho Next Cloud?
Cách hỏi khác: Kiểm tra kết nối Next Cloud; Test kết nối Next Cloud
Hệ thống kiểm tra sự tồn tại của tên miền, mật khẩu và tên người dùng Next Cloud. Hệ thống thực hiện kết nối đến Next Cloud với thông tin đã cấu hình và kiểm tra mã trạng thái phản hồi từ Next Cloud. Nếu mã trạng thái là 207, hệ thống cập nhật trạng trạng thái Active thành True, Hide Active thành True và hiển thị thông báo thành công: Connection Test Succeeded!, Everything seems properly set up!. Nếu mã trạng thái khác 207, hệ thống cập nhật trạng thái Active thành False, Hide Active thành False và hiển thị thông báo thất bại: Connection Test Failed!, An error occurred while testing the connection. Nếu xảy ra lỗi trong quá trình kết nối, hệ thống cập nhật trạng thái Active thành False. Xem mục Test Connection.

#### db.backup.configure: Cấu hình sao lưu cơ sở dữ liệu: Làm thế nào để lấy mã xác thực cho Google Drive?
Cách hỏi khác: Lấy mã xác thực Google Drive; Kết nối Google Drive
Hệ thống lấy URL cơ sở từ cấu hình hệ thống. Hệ thống tạo URL quay lại sau khi xác thực dựa trên ID cấu hình và hành động hiển thị. Hệ thống mã hóa các tham số bao gồm mã định danh khách hàng, phạm vi quyền truy cập và địa chỉ chuyển hướng. Hệ thống tạo URL xác thực đến Google và mở cửa sổ trình duyệt để người dùng thực hiện xác thực. Xem mục nút Lấy mã xác thực Google Drive.

#### db.backup.configure: Cấu hình sao lưu cơ sở dữ liệu: Tại sao hệ thống báo lỗi khi lưu thay đổi Database Name?
Cách hỏi khác: Lỗi Database Name; Tại sao không lưu được tên cơ sở dữ liệu
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### db.backup.configure: Cấu hình sao lưu cơ sở dữ liệu: Hệ thống tự động thực hiện hành động gì cho nghiệp vụ Backup?
Cách hỏi khác: Tác vụ tự động Backup; Lịch chạy tự động
Hệ thống có thiết lập công việc tự động cho nghiệp vụ Backup: Automatic Database Backup với tần suất 1 ngày. Hành động tự động là hệ thống thực hiện gửi email thông báo. Hệ thống gửi thông báo thành công với tiêu đề Database Backup Successful: [Tên cơ sở dữ liệu] và thông báo thất bại với tiêu đề Database Backup Failed: [Tên cơ sở dữ liệu]. Xem mục Tự động chạy và thông báo.

#### db.backup.configure: Cấu hình sao lưu cơ sở dữ liệu: Làm thế nào để lấy mã xác thực cho Dropbox?
Cách hỏi khác: Lấy mã xác thực Dropbox; Kết nối Dropbox
Hệ thống mở cửa sổ trình duyệt cho phép thiết lập mã xác thực Dropbox. Xem mục nút Lấy mã xác thực Dropbox.

#### db.backup.configure: backup.configure: Các trường nào là bắt buộc khi cấu hình sao lưu?
Cách hỏi khác: Thông tin bắt buộc cấu hình sao lưu
Xem mục Cấu hình trước khi dùng.
Các trường bắt buộc khai báo gồm Tên, Tên cơ sở dữ liệu, Mật khẩu chính và Định dạng sao lưu.

#### db.backup.configure: backup.configure: Hệ thống tự động điền những gì khi tạo mới cấu hình?
Cách hỏi khác: Giá trị mặc định khi tạo mới
Xem mục Giá trị tự động điền.
Khi tạo mới, hệ thống mặc định Backup Format là Zip, SFTP Port là 22, FTP Port là 21 và Active là False.

#### db.backup.configure: backup.configure: Khi thay đổi Backup Destination, hệ thống tự động cập nhật trường nào?
Cách hỏi khác: Thay đổi đích sao lưu
Xem mục Giá trị tự động điền.
Khi đổi Backup Destination, hệ thống tự động điền trường Hide Active.

#### db.backup.configure: backup.configure: Nút Test Connection có tác dụng gì?
Cách hỏi khác: Kiểm tra kết nối sao lưu
Xem mục Nút bấm và chức năng.
Nút này dùng để kiểm tra kết nối với các dịch vụ lưu trữ như FTP, SFTP, Amazon S3 hoặc Next Cloud. Hệ thống sẽ kiểm tra thông tin máy chủ, đăng nhập và mật khẩu, sau đó cập nhật trạng thái Active và Hide Active dựa trên kết quả kết nối.

#### db.backup.configure: backup.configure: Làm thế nào để lấy mã xác thực cho OneDrive?
Cách hỏi khác: Lấy mã xác thực OneDrive
Xem mục Nút bấm và chức năng.
Nhấn nút Lấy mã xác thực OneDrive trên cấu hình sao lưu cơ sở dữ liệu. Hệ thống sẽ lấy URL cơ sở, ID hành động và các tham số xác thực như Khóa khách hàng OneDrive, Phạm vi và URL chuyển hướng để điều hướng người dùng đến trang xác thực của Microsoft.

#### db.backup.configure: backup.configure: Ai có quyền quản lý cấu hình sao lưu?
Cách hỏi khác: Phân quyền cấu hình sao lưu
Xem mục Phân quyền.
Nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với cấu hình sao lưu cơ sở dữ liệu. Các chức năng lấy mã xác thực và làm mới mã thông báo cho OneDrive và Google Drive được thực hiện vượt phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Settings ‣ Technical ‣ Automatic Database Backup ‣ Backup Configuration.

Các danh mục cần khai báo trước:
- Người dùng.

Các trường bắt buộc khai báo:
- Tên.
- Tên cơ sở dữ liệu.
- Mật khẩu chính.
- Định dạng sao lưu.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Lấy mã xác thực cho Dropbox bằng cách nhấn nút Lấy mã xác thực Dropbox.
2. Lấy mã xác thực cho Google Drive bằng cách nhấn nút Lấy mã xác thực Google Drive.
3. Lấy mã xác thực cho OneDrive bằng cách nhấn nút Lấy mã xác thực OneDrive.
4. Kiểm tra kết nối cho các loại đích sao lưu khác nhau bằng nút Test Connection.

### Kiểm tra kết nối

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Test Connection | - | Backup Destination không thuộc (FTP, SFTP) |
| - | - | Test Connection | - | Backup Destination khác Next Cloud |
| - | - | Test Connection | - | Backup Destination khác Amazon S3 |

> **Lưu ý:** Các nút Lấy mã xác thực Dropbox, Lấy mã xác thực Google Drive và Lấy mã xác thực OneDrive luôn hiển thị trên giao diện.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Thiết lập kết nối và cấu hình sao lưu
1. Truy cập menu Backup Configuration.
2. Nhập các thông tin bắt buộc:
   - Name
   - Database Name
   - Master Password
   - Backup Format
3. Tùy chọn lấy mã xác thực dựa trên dịch vụ lưu trữ:
   - Nhấn Lấy mã xác thực Dropbox để kết nối với Dropbox.
   - Nhấn Lấy mã xác thực Google Drive để kết nối với Google Drive.
   - Nhấn Lấy mã xác thực OneDrive để kết nối với OneDrive.
4. Kiểm tra kết nối cho các dịch vụ lưu trữ khác:
   - Nếu Backup Destination không thuộc (FTP, SFTP), nhấn Test Connection.
   - Nếu Backup Destination khác Next Cloud, nhấn Test Connection.
   - Nếu Backup Destination khác Amazon S3, nhấn Test Connection.
5. Hệ thống cập nhật trạng thái Active và Hide Active sau khi thực hiện kiểm tra kết nối.

Kết quả: Hệ thống ghi nhận cấu hình sao lưu và xác nhận kết nối với dịch vụ lưu trữ được chọn.

## Kịch bản minh họa

Kịch bản này mô tả việc kiểm tra kết nối đến dịch vụ lưu trữ đám mây Amazon S3.

1. Người dùng đảm bảo đã nhập thông tin Khóa truy cập AWS và Khóa bí mật truy cập AWS trên cấu hình sao lưu.
2. Người dùng nhấn nút Test Connection.
3. Hệ thống kiểm tra thông tin khóa và thực hiện kết nối đến Bucket với tên File Bucket.
4. Nếu kết nối thành công (mã trạng thái HTTP là 200):
   - Hệ thống tự động cập nhật trạng thái Hoạt động thành True.
   - Hệ thống tự động cập nhật trạng thái Ẩn hoạt động thành True.
   - Hệ thống hiển thị thông báo thành công "Connection Test Succeeded!".
5. Nếu kết nối thất bại hoặc có lỗi xảy ra:
   - Hệ thống tự động cập nhật trạng thái Hoạt động thành False.
   - Hệ thống tự động cập nhật trạng thái Ẩn hoạt động thành False.
   - Hệ thống hiển thị thông báo lỗi "Connection Test Failed!".

Kết quả:
- Các trường Hoạt động và Ẩn hoạt động thay đổi giá trị tương ứng với kết quả kiểm tra.
- Không sinh chứng từ.
- Bút toán Nợ/Có được ghi theo trường cấu hình (không có số liệu minh họa).

### Kiểm tra kết nối với Next Cloud

Kịch bản này mô tả việc kiểm tra kết nối đến dịch vụ lưu trữ Next Cloud.

1. Người dùng đảm bảo đã nhập Tên người dùng Next Cloud, Mật khẩu Next Cloud và Tên miền Next Cloud.
2. Người dùng nhấn nút Test Connection.
3. Hệ thống kiểm tra sự tồn tại của các thông tin cấu hình và thực hiện kết nối đến Next Cloud.
4. Hệ thống kiểm tra mã trạng thái phản hồi từ Next Cloud:
   - Nếu mã trạng thái là 207:
     - Hệ thống tự động cập nhật trạng thái Active thành True.
     - Hệ thống tự động cập nhật trạng thái Hide Active thành True.
     - Hệ thống hiển thị thông báo thành công: "Connection Test Succeeded!, Everything seems properly set up!".
   - Nếu mã trạng thái khác 207:
     - Hệ thống tự động cập nhật trạng thái Active thành False.
     - Hệ thống tự động cập nhật trạng thái Hide Active thành False.
     - Hệ thống hiển thị thông báo thất bại: "Connection Test Failed!, An error occurred while testing the connection.".
5. Nếu xảy ra lỗi trong quá trình kết nối, hệ thống tự động cập nhật trạng thái Active thành False.

Kết quả:
- Các trường Active và Hide Active thay đổi giá trị tương ứng với kết quả kiểm tra.
- Không sinh chứng từ.
- Bút toán Nợ/Có được ghi theo trường cấu hình (không có số liệu minh họa).

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (53 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Add the name | Tùy chỉnh Xboss |
| Database Name | Database Name | Name of the database | Tùy chỉnh Xboss |
| Master Password | Master Password | Master password | Tùy chỉnh Xboss |
| Backup Format | Backup Format | Format of the backup | Tùy chỉnh Xboss |
| Backup Destination | Backup Destination | Destination of the backup | Tùy chỉnh Xboss |
| Backup Path | Backup Path | Local storage directory path | Tùy chỉnh Xboss |
| SFTP Host | SFTP Host | SFTP host details | Tùy chỉnh Xboss |
| SFTP Port | SFTP Port | SFTP port details | Tùy chỉnh Xboss |
| SFTP User | SFTP User | SFTP user details | Tùy chỉnh Xboss |
| SFTP Password | SFTP Password | SFTP password | Tùy chỉnh Xboss |
| SFTP Path | SFTP Path | SFTP path details | Tùy chỉnh Xboss |
| FTP Host | FTP Host | FTP host details | Tùy chỉnh Xboss |
| FTP Port | FTP Port | FTP port details | Tùy chỉnh Xboss |
| FTP User | FTP User | FTP user details | Tùy chỉnh Xboss |
| FTP Password | FTP Password | FTP password | Tùy chỉnh Xboss |
| FTP Path | FTP Path | FTP path details | Tùy chỉnh Xboss |
| Dropbox Client ID | Dropbox Client ID | Client id of the dropbox | Tùy chỉnh Xboss |
| Dropbox Client Secret | Dropbox Client Secret | Client secret id of the dropbox | Tùy chỉnh Xboss |
| Dropbox Refresh Token | Dropbox Refresh Token | Refresh token for the dropbox | Tùy chỉnh Xboss |
| Dropbox Token Generated | Dropbox Token Generated | Is the dropbox token generated or not? | Tùy chỉnh Xboss |
| Dropbox Folder | Dropbox Folder | Dropbox folder | Tùy chỉnh Xboss |
| Active | Active | Activate the Scheduled Action or not | Tùy chỉnh Xboss |
| Hide Active | Hide Active | Make active field to readonly | Tùy chỉnh Xboss |
| Remove Old Backups | Remove Old Backups | Remove old backups | Tùy chỉnh Xboss |
| Remove After | Remove After | Automatically delete stored backups after this specified number of days | Tùy chỉnh Xboss |
| Drive Folder ID | Drive Folder ID | Folder id of the drive | Tùy chỉnh Xboss |
| Notify User | Notify User | Send an email notification to user whenthe backup operation is successfulor failed | Tùy chỉnh Xboss |
| User | User | Name of the user | Tùy chỉnh Xboss |
| Backup Filename | Backup Filename | For Storing generated backup filename | Tùy chỉnh Xboss |
| Exception | Exception | Exception Encountered while Backupgeneration | Tùy chỉnh Xboss |
| Onedrive Client ID | Onedrive Client ID | Client ID of the onedrive | Tùy chỉnh Xboss |
| Onedrive Client Secret | Onedrive Client Secret | Client secret id of the onedrive | Tùy chỉnh Xboss |
| Onedrive Access Token | Onedrive Access Token | Access token for one drive | Tùy chỉnh Xboss |
| Onedrive Refresh Token | Onedrive Refresh Token | Refresh token for one drive | Tùy chỉnh Xboss |
| Onedrive Token Validity | Onedrive Token Validity | Token validity date | Tùy chỉnh Xboss |
| Folder ID | Folder ID | Folder id of the onedrive | Tùy chỉnh Xboss |
| onedrive Tokens Generated | onedrive Tokens Generated | Whether to generate onedrive token? | Tùy chỉnh Xboss |
| Google drive Refresh Token | Google drive Refresh Token | Refresh token for google drive | Tùy chỉnh Xboss |
| Google Drive Access Token | Google Drive Access Token | Access token for google drive | Tùy chỉnh Xboss |
| Google drive Token Generated | Google drive Token Generated | Google drive token generated or not | Tùy chỉnh Xboss |
| Google Drive Client ID | Google Drive Client ID | Lưu mã định danh cho dịch vụ Google Drive. | Tùy chỉnh Xboss |
| Google Drive Client Secret | Google Drive Client Secret | Lưu mã bí mật cho dịch vụ Google Drive. | Tùy chỉnh Xboss |
| Google Drive Token Validity | Google Drive Token Validity | Lưu thời hạn của mã xác thực Google Drive. | Tùy chỉnh Xboss |
| Onedrive Redirect URI | Onedrive Redirect URI | Lưu địa chỉ chuyển hướng cho dịch vụ Onedrive. | Tùy chỉnh Xboss |
| Google Drive Redirect URI | Google Drive Redirect URI | Lưu địa chỉ chuyển hướng cho dịch vụ Google Drive. | Tùy chỉnh Xboss |
| Domain Name | Domain Name | Lưu tên miền của hệ thống. | Tùy chỉnh Xboss |
| User Name | User Name | Lưu tên đăng nhập cho tài khoản Nextcloud. | Tùy chỉnh Xboss |
| Password | Password | Lưu mật khẩu cho tài khoản Nextcloud. | Tùy chỉnh Xboss |
| Next Cloud Folder Id | Next Cloud Folder Id | Field used to store the unique identifier for a Nextcloud folder. | Tùy chỉnh Xboss |
| Amazon S3 Access Key | Amazon S3 Access Key | Lưu mã truy cập cho dịch vụ Amazon S3. | Tùy chỉnh Xboss |
| Amazon S3 Secret Key | Amazon S3 Secret Key | Lưu mã bí mật cho dịch vụ Amazon S3. | Tùy chỉnh Xboss |
| Bucket Name | Bucket Name | Lưu tên của thùng chứa dữ liệu Amazon S3. | Tùy chỉnh Xboss |
| File Name | File Name | Lưu tên thư mục trong thùng chứa Amazon S3. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Database Name | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Master Password | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Backup Format | Người dùng nhập | mặc định Zip | Luôn bắt buộc | Luôn sửa được |
| Backup Destination | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Backup Path | Người dùng nhập | - | Khi Backup Destination là Local Storage | Luôn sửa được |
| SFTP Host | Người dùng nhập | - | Khi Backup Destination là SFTP | Luôn sửa được |
| SFTP Port | Người dùng nhập | mặc định 22 | Khi Backup Destination là SFTP | Luôn sửa được |
| SFTP User | Người dùng nhập | - | Khi Backup Destination là SFTP | Luôn sửa được |
| SFTP Password | Người dùng nhập | - | Khi Backup Destination là SFTP | Luôn sửa được |
| SFTP Path | Người dùng nhập | - | Khi Backup Destination là SFTP | Luôn sửa được |
| FTP Host | Người dùng nhập | - | Khi Backup Destination là FTP | Luôn sửa được |
| FTP Port | Người dùng nhập | mặc định 21 | Khi Backup Destination là FTP | Luôn sửa được |
| FTP User | Người dùng nhập | - | Khi Backup Destination là FTP | Luôn sửa được |
| FTP Password | Người dùng nhập | - | Khi Backup Destination là FTP | Luôn sửa được |
| FTP Path | Người dùng nhập | - | Khi Backup Destination là FTP | Luôn sửa được |
| Dropbox Client ID | Người dùng nhập | - | Khi Backup Destination là Dropbox | Luôn sửa được |
| Dropbox Client Secret | Người dùng nhập | - | Khi Backup Destination là Dropbox | Luôn sửa được |
| Dropbox Refresh Token | Người dùng nhập | - | - | Luôn sửa được |
| Dropbox Token Generated | Tự tính | tự tính từ Dropbox Refresh Token | - | Luôn sửa được |
| Dropbox Folder | Người dùng nhập | - | Khi Backup Destination là Dropbox | Luôn sửa được |
| Active | Người dùng nhập | mặc định False | - | Khóa khi Hide Active là sai |
| Hide Active | Người dùng nhập | điền khi đổi Backup Destination | - | Luôn sửa được |
| Remove Old Backups | Người dùng nhập | - | - | Luôn sửa được |
| Remove After | Người dùng nhập | - | Khi Remove Old Backups là đúng | Luôn sửa được |
| Drive Folder ID | Người dùng nhập | - | Khi Backup Destination là Google Drive | Luôn sửa được |
| Notify User | Người dùng nhập | - | - | Luôn sửa được |
| User | Người dùng nhập | - | - | Luôn sửa được |
| Backup Filename | Người dùng nhập | - | - | Luôn sửa được |
| Exception | Người dùng nhập | - | - | Luôn sửa được |
| Onedrive Client ID | Người dùng nhập | - | Khi Backup Destination là Onedrive | Luôn sửa được |
| Onedrive Client Secret | Người dùng nhập | - | Khi Backup Destination là Onedrive | Luôn sửa được |
| Onedrive Access Token | Người dùng nhập | - | - | Luôn sửa được |
| Onedrive Refresh Token | Người dùng nhập | - | - | Luôn sửa được |
| Onedrive Token Validity | Người dùng nhập | - | - | Luôn sửa được |
| Folder ID | Người dùng nhập | - | Khi Backup Destination là Onedrive | Luôn sửa được |
| onedrive Tokens Generated | Tự tính | tự tính từ Onedrive Access Token, Onedrive Refresh Token | - | Luôn sửa được |
| Google drive Refresh Token | Người dùng nhập | - | - | Luôn sửa được |
| Google Drive Access Token | Người dùng nhập | - | - | Luôn sửa được |
| Google drive Token Generated | Tự tính | tự tính từ Google Drive Access Token, Google drive Refresh Token | - | Luôn sửa được |
| Google Drive Client ID | Người dùng nhập | - | Khi Backup Destination là Google Drive | Luôn sửa được |
| Google Drive Client Secret | Người dùng nhập | - | Khi Backup Destination là Google Drive | Luôn sửa được |
| Google Drive Token Validity | Người dùng nhập | - | - | Luôn sửa được |
| Onedrive Redirect URI | Tự tính | tự tính từ Onedrive Redirect URI, Google Drive Redirect URI | Khi Backup Destination là Onedrive | Luôn sửa được |
| Google Drive Redirect URI | Tự tính | tự tính từ Onedrive Redirect URI, Google Drive Redirect URI | - | Luôn sửa được |
| Domain Name | Người dùng nhập | - | - | Luôn sửa được |
| User Name | Người dùng nhập | - | - | Luôn sửa được |
| Password | Người dùng nhập | - | - | Luôn sửa được |
| Next Cloud Folder Id | Người dùng nhập | - | - | Luôn sửa được |
| Amazon S3 Access Key | Người dùng nhập | - | - | Luôn sửa được |
| Amazon S3 Secret Key | Người dùng nhập | - | - | Luôn sửa được |
| Bucket Name | Người dùng nhập | - | - | Luôn sửa được |
| File Name | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Backup Format:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Zip | Định dạng nén Zip |
| Dump | Định dạng trích xuất dữ liệu |

Giá trị của Backup Destination:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Local Storage | - |
| Google Drive | - |
| FTP | - |
| SFTP | - |
| Dropbox | - |
| Onedrive | - |
| Next Cloud | - |
| Amazon S3 | - |

## Giá trị tự động điền

Lúc tạo mới:
- Backup Format: mặc định Zip
- SFTP Port: mặc định 22
- FTP Port: mặc định 21
- Active: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Backup Destination: hệ thống điền Hide Active

Khi bấm nút:
- Test Connection: ghi Active, Hide Active

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_get_dropbox_auth_code | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_get_gdrive_auth_code | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_get_onedrive_auth_code | luôn hiện | - | Tùy chỉnh Xboss | có |
| Test Connection | ẩn khi Backup Destination không thuộc (FTP, SFTP) | - | Tùy chỉnh Xboss | có |
| Test Connection | ẩn khi Backup Destination khác Next Cloud | - | Tùy chỉnh Xboss | có |
| Test Connection | ẩn khi Backup Destination khác Amazon S3 | - | Tùy chỉnh Xboss | có |

#### Test Connection
- Kích hoạt: nút Test Connection trên cấu hình sao lưu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Backup Destination không thuộc (FTP, SFTP)
- Các bước xử lý:
  1. Hệ thống kiểm tra loại đích sao lưu.
  2. Nếu là sftp, hệ thống thiết lập kết nối qua máy chủ với thông tin máy chủ, tên đăng nhập và mật khẩu.
  3. Nếu là ftp, hệ thống kết nối đến máy chủ FTP và đăng nhập bằng tên đăng nhập và mật khẩu.
  4. Nếu có lỗi kết nối, hệ thống hiển thị thông báo lỗi tương ứng với loại kết nối.
  5. Nếu kết nối thành công, hệ thống cập nhật trạng thái Active và Hide Active.
  6. Hệ thống hiển thị thông báo kết nối thành công.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Active và Hide Active được cập nhật; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: hiển thị thông báo thành công trên giao diện
- Hoàn tác: không hoàn tác được

#### Test Connection
- Kích hoạt: nút Test Connection trên Cấu hình sao lưu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Backup Destination khác Amazon S3. Thiếu thì hệ thống báo "Bucket not found. Please check the bucket name and try again."
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có thông tin Khóa truy cập AWS và Khóa bí mật truy cập AWS
  2. Hệ thống thực hiện kết nối đến Bucket với tên File Bucket
  3. Nếu kết nối thành công (mã trạng thái HTTP là 200):
     - Hệ thống cập nhật trạng thái Hoạt động thành True
     - Hệ thống cập nhật trạng thái Ẩn hoạt động thành True
     - Hệ thống hiển thị thông báo thành công "Connection Test Succeeded!"
  4. Nếu kết nối thất bại hoặc có lỗi xảy ra:
     - Hệ thống cập nhật trạng thái Hoạt động thành False
     - Hệ thống cập nhật trạng thái Ẩn hoạt động thành False
     - Hệ thống hiển thị thông báo lỗi "Connection Test Failed!"
- Dữ liệu tự lấy: -
- Kết quả: trường Hoạt động và Ẩn hoạt động thay đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Test Connection
- Kích hoạt: nút Test Connection trên cấu hình sao lưu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Backup Destination khác Next Cloud; có tên người dùng Next Cloud, mật khẩu Next Cloud và tên miền Next Cloud.
- Các bước xử lý:
  1. Hệ thống kiểm tra sự tồn tại của tên miền, mật khẩu và tên người dùng Next Cloud.
  2. Hệ thống thực hiện kết nối đến Next Cloud với thông tin đã cấu hình.
  3. Hệ thống kiểm tra mã trạng thái phản hồi từ Next Cloud.
  4. Nếu mã trạng thái là 207:
     - Hệ thống cập nhật trạng thái Active thành True.
     - Hệ thống cập nhật trạng thái Hide Active thành True.
     - Hệ thống hiển thị thông báo thành công: Connection Test Succeeded!, Everything seems properly set up!
  5. Nếu mã trạng thái khác 207:
     - Hệ thống cập nhật trạng thái Active thành False.
     - Hệ thống cập nhật trạng thái Hide Active thành False.
     - Hệ thống hiển thị thông báo thất bại: Connection Test Failed!, An error occurred while testing the connection.
  6. Nếu xảy ra lỗi trong quá trình kết nối:
     - Hệ thống cập nhật trạng thái Active thành False.
- Dữ liệu tự lấy: không có
- Kết quả: trường Active và Hide Active thay đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Lấy mã xác thực OneDrive trên cấu hình sao lưu cơ sở dữ liệu
- Ai được chạy: chưa xácính [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy URL cơ sở từ cấu hình web.base.url.
  2. Hệ thống lấy ID của hành động cấu hình sao lưu cơ sở dữ liệu.
  3. Hệ thống tạo URL quay trở lại gồm ID cấu hình, ID hành động và loại giao diện.
  4. Hệ thống chuẩn bị các tham số xác thực bao gồm:
     - Loại phản hồi: code
     - Mã định danh khách hàng: lấy từ trường Khóa khách hàng OneDrive
     - Trạng thái: chứa ID cấu hình và URL quay trở lại
     - Phạm vi: lấy từ cấu hình phạm vi OneDrive
     - URL chuyển hướng: URL cơ sở kết hợp với đường dẫn xác thực OneDrive
     - Yêu cầu: đồng ý
     - Loại truy cập: ngoại tuyến
  5. Hệ thống kết hợp URL ủy quyền của Microsoft với các tham số đã mã hóa.
  6. Hệ thống điều hướng người dùng đến trang xác thực của Microsoft.
- Dữ liệu tự lấy: Khóa khách hàng OneDrive lấy từ cấu hình
- Kết quả: Hệ thống mở cửa sổ trình duyệt để lấy mã xác thực; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Lấy mã xác thực Google Drive trên cấu hình sao lưu cơ sở dữ liệu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy URL cơ sở từ cấu hình hệ thống
  2. Hệ thống tạo URL quay lại sau khi xác thực dựa trên ID cấu hình và hành động hiển thị
  3. Hệ thống mã hóa các tham số bao gồm mã định danh khách hàng, phạm vi quyền truy cập và địa chỉ chuyển hướng
  4. Hệ thống tạo URL xác thực đến Google
  5. Hệ thống mở cửa sổ trình duyệt để người dùng thực hiện xác thực
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ trình duyệt xác thực; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Lấy mã xác thực Dropbox trên Cấu hình sao lưu cơ sở dữ liệu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ trình duyệt cho phép thiết lập mã xác thực Dropbox
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Backup Destination | "The boto3 python library is not installed, Amazon S3 features won't be fully available." | [?] |
| Lưu thay đổi Backup Destination | "The dropbox python library is not installed, Dropbox features won't be fully available." | [?] |
| Lưu thay đổi Backup Destination | "The nextcloud python library is not installed, Next Cloud features won't be fully available." | [?] |
| Lưu thay đổi Backup Destination | "The paramiko python library is not installed, SFTP features won't be fully available." | [?] |
| Lưu thay đổi Database Name | "Invalid Database Name!" | [?] |
| Lưu thay đổi Database Name | "Invalid Master Password!" | [?] |
| Bấm nút Test Connection | "SFTP Exception: %s" | [?] |
| Bấm nút Test Connection | "FTP Exception: %s" | [?] |
| Bấm nút Test Connection | "Bucket not found. Please check the bucket name and try again." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Active | Khóa khi Hide Active là sai | Không thể chỉnh sửa |
| - | - | - |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?]
*   Xóa: Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống có thiết lập công việc tự động cho nghiệp vụ Backup : Automatic Database Backup.

Cấu hình tự động
- Tần suất: 1 ngày.
- Trạng thái hoạt động: Không hoạt động (mặc định tắt).
- Số lần gọi: -1.
- Lựa chọn bản ghi: theo cấu hình khi cài [?].
- Hành động tự động: Hệ thống thực hiện gửi email thông báo.

Thông báo qua Email
Hệ thống gửi thông báo cho người dùng dựa trên kết quả thực hiện:
- Thông báo thành công:
  - Tên: Database Backup: Notification Successful
  - Tiêu đề: Database Backup Successful: [Tên cơ sở dữ liệu]
  - Người nhận: Người dùng thực hiện tác vụ.
- Thông báo thất bại:
  - Tên: Database Backup: Notification Failed
  - Tiêu đề: Database Backup Failed: [Tên cơ sở dữ liệu]
  - Người nhận: Người dùng thực hiện tác vụ.

Tác động phụ
Hệ thống thực hiện gửi email khi chạy tác vụ tự động.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Access Rights | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường Công ty và có quy tắc lọc tương ứng. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với cấu hình sao lưu cơ sở dữ liệu. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng thực hiện vượt phân quyền để đảm bảo luồng nghiệp vụ hệ thống.

Vai trò Quản trị hệ thống có quyền quản lý cấu hình sao lưu [?]. Các chức năng lấy mã xác thực và làm mới mã thông báo cho OneDrive và Google Drive được thực hiện vượt phân quyền.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-002 | Hệ thống kiểm tra quyền truy cập của người dùng thực hiện việc sao lưu dữ liệu. Hệ thống chỉ cho phép người dùng có quyền tương đương với người chạy tác vụ tự động (cron job) thực hiện thao tác này. | Việc kiểm tra này đảm bảo an toàn dữ liệu và ngăn chặn hành vi trái phép từ các tài khoản không đủ quyền. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/db_backup_configure.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế bảo mật quan trọng cho chức năng sao lưu. |
| HT-CNTT-003 | Hệ thống sử dụng quyền hệ thống để lấy URL cơ sở từ cấu hình hệ thống. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/db_backup_configure.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-CNTT-004 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình và thực hiện hành động lấy mã xác thực Google Drive. | Việc sử dụng quyền hệ thống là cần thiết để truy cập thông các tham số cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/db_backup_configure.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn cho các chức năng liên quan đến cấu hình hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/he_thong_cntt/db_backup_configure.md](../../_tech/he_thong_cntt/db_backup_configure.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
