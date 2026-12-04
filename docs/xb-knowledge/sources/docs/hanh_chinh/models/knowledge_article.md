---
title: Bài viết kiến thức
linh_vuc: -
loai: chung_tu
model: knowledge.article
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Bài viết kiến thức

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Bài viết kiến thức không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện các thao tác nghiệp vụ trên Bài viết kiến thức, sử dụng nút Send to Trash để chuyển vào thùng rác và nút Restore để khôi phục.
- [Trường và công thức chính](#công-thức-tính): Phần được xác định dựa trên không gian làm việc và quyền truy cập của thành viên.
- [Nút chính](#nút-bấm-và-chức-năng): Restore, Send to Trash, Lưu thay đổi, Tạo mới
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Giai đoạn Kiến thức, Chứng từ khác

## Hỏi đáp nhanh

#### Bài viết kiến thức: Làm thế nào để xóa một bài viết?
Cách hỏi khác: Cách xóa bài viết; Cách chuyển bài viết vào thùng rác
Chọn bản ghi cần xử lý và nhấn nút Send to Trash. Bản ghi chuyển sang trạng thái đã xóa.
Xem mục Hướng dẫn thao tác

#### Bài viết kiến thức: Tại sao không thể cập nhật một số trường thông tin?
Cách hỏi khác: Tại sao không sửa được nội dung; Tại sao trường bị khóa?
Hệ thống quy định một số trường không thể sửa tùy theo trạng thái hiện tại. Ví dụ: trường Thân và Emoji không thể sửa khi ở trạng thái Đã khoá, không Có thể sửa hoặc không Đang hoạt động. Các trường URL bài viết, Chỉnh sửa lần cuối bởi và Chỉnh sửa vừa không cho phép sửa tay vì hệ thống tự động cập nhật.
Xem mục Sửa và xóa theo trạng thái

#### Bài viết kiến thức: Hệ thống xử lý thế nào khi nhấn nút Send to Trash?
Cách hỏi khác: Nút Send to Trash làm gì?; Chuyển vào thùng rác thì hệ thống làm gì?
Hệ thống xác định các bài viết con có thể ghi được của bài viết hiện tại và chuyển trạng thái hoạt động của chúng sang không hoạt động. Sau đó, hệ thống đánh dấu các bài viết này là cần xóa, gửi thông báo xóa và chuyển hướng người dùng về trang chủ hiển thị các bài viết có quyền truy cập.
Xem mục Nút bấm và chức năng

#### Bài viết kiến thức: Tại sao không thể tạo mẫu mới?
Cách hỏi khác: Tại sao không tạo được mẫu; Lỗi không cho tạo mẫu
Hệ thống không cho phép người dùng không thuộc nhóm hệ thống tạo mẫu mới. Nếu thực hiện, hệ thống báo lỗi "You are not allowed to create a new template."
Xem mục Nút bấm và chức năng

#### Bài viết kiến thức: Hệ thống tự động làm gì khi lưu thay đổi cho một bài viết?
Cách hỏi khác: Lưu thay đổi có gì đặc biệt?; Hệ thống tự động cập nhật gì khi lưu?
Hệ thống kiểm tra quyền cập nhật mẫu, quyền cập nhật loại bài viết và quyền truy cập nội bộ. Nếu có cập nhật nội dung, hệ thống tự động xử lý sự phân kỳ lịch sử và cập nhật ngày chỉnh sửa cuối cùng cùng ID người chỉnh sửa cuối cùng.
Xem mục Nút bấm và chức năng

#### Bài viết kiến thức: Làm thế nào để tính toán ngày xóa của một bài viết?
Cách hỏi khác: Ngày xóa tính như thế nào?; Cách tính ngày xóa trong thùng rác
Ngày xóa được tính bằng cách lấy Ngày cập nhật cộng với Số ngày giới hạn trong thùng rác. Ví dụ: nếu hệ thống cấu hình số ngày giới hạn là 30 ngày và bài viết A được chuyển vào thùng rác vào ngày 01/01/2023, thì Ngày xoá của bài viết A sẽ là ngày 31/01/2023.
Xem mục Công thức tính

#### Bài viết kiến thức: Làm thế nào để biết một bài viết có thuộc tính là bài viết con của hạng mục bài viết không?
Cách hỏi khác: Cách kiểm tra con của hạng mục bài viết; Kiểm tra con của hạng mục bài viết
Hệ thống xác định Có nếu bài viết có ít nhất một bài viết con có thuộc tính là bài viết bình thường là True.
Xem mục Công thức tính.

#### Bài viết kiến thức: Người dùng có thể xem bài viết không?
Cách hỏi khác: Quyền xem bài viết; Ai có thể xem bài viết?
Người dùng có thể xem nếu bài viết được phép xem bởi mọi người hoặc người dùng là thành viên của bài viết nếu bài viết chỉ dành cho thành viên.
Xem mục Công thức tính.

#### Bài viết kiến thức: Các trường thông tin nào không thể chỉnh sửa thủ công?
Cách hỏi khác: Trường nào không cho sửa; Chỉnh sửa trường nào?
Các trường Thân, Emoji, Đã khoá, URL bài viết và Chỉnh sửa lần cuối bởi không thể sửa hoặc không cho sửa tay. Các trường này được hệ thống tự động cập nhật hoặc tự tính toán.
Xem mục Sửa và xóa theo trạng thái.

#### Bài viết kiến thức: Hệ thống tự động lấy dữ liệu từ đâu khi tạo mới bài viết?
Cách hỏi khác: Dữ liệu tạo mới lấy từ đâu; Tự động lấy dữ liệu khi tạo mới
Hệ thống tự động lấy nội dung từ tên bài viết nếu người dùng không nhập nội dung và không có nội dung. Hệ thống cũng tự động lấy ngày chỉnh sửa cuối cùng và ID người chỉnh sửa cuối cùng từ hệ thống.
Xem mục Nút bấm và chức năng.

#### Bài viết kiến thức: Khi nào hệ thống báo lỗi không cho phép cập nhật mẫu?
Cách hỏi khác: Lỗi cập nhật mẫu; Tại sao không cập nhật được mẫu?
Hệ thống báo lỗi nếu người dùng không thuộc nhóm hệ thống và cố gắng cập nhật mẫu hoặc thay đổi thuộc tính loại bài viết.
Xem mục Nút bấm và chức năng.

#### Bài viết kiến thức: Hệ thống có tạo ra bút toán kế toán hay phiếu kho khi thực hiện các hành động này không?
Cách hỏi khác: Có bút toán kế toán không; Có phiếu kho không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Knowledge → Search.

Các danh mục cần khai báo trước:
- Ảnh bìa bài viết
- Bài viết cha có quyền được kế thừa
- Bài viết cha
- Bài viết menu
- Giai đoạn hạng mục
- Chỉnh sửa lần cuối bởi
- Danh mục mẫu

Cách cấp số chứng từ: không có.

## Quy trình

Bài viết kiến thức không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng thực hiện các thao tác nghiệp vụ trên Bài viết kiến thức.
2. Người dùng có thể sử dụng nút Send to Trash để chuyển bài viết vào thùng rác.
3. Người dùng có thể sử dụng nút Restore để khôi phục bài viết từ thùng rác.
4. Nút [?] hiện khi không được yêu thích.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Templates.
2. Chọn nút Create (chưa xác định [?]).
3. Nhập thông tin vào các trường bắt buộc (chưa xác định [?]).
4. Nhấn nút Save (chưa xác định [?]).
Kết quả: Hệ thống tạo mới bản ghi trong danh sách.

### Hủy
1. Chọn bản ghi cần xử lý.
2. Nhấn nút Send to Trash.
Kết quả: Bản ghi chuyển sang trạng thái đã xóa.

### Khôi phục
1. Truy cập menu Trashed.
2. Chọn bản ghi cần khôi phục.
3. Nhấn nút Restore.
Kết quả: Bản ghi quay trở lại danh sách chính.

## Kịch bản minh họa

Kịch bản này mô tả quá trình khôi phục một bài viết kiến thức từ thùng rác khi bài viết đó không có các mục con thuộc loại Bài viết con (Article Item) đang bị xóa.

1. Người dùng chọn bài viết trong thùng rác và nhấn nút Restore.
2. Hệ thống kiểm tra các mục con thuộc loại Bài viết con của bài viết cha đang bị xóa. Vì không có mục con nào bị xóa, hệ thống tiếp tục xử lý.
3. Hệ thống xác định các bài viết con có quyền ghi và thực hiện khôi phục đồng thời với bài viết hiện tại.
4. Hệ thống cập nhật trạng thái xóa của các bài viết cần khôi phục thành không xóa.
5. Hệ thống thực hiện đồng bộ hóa quyền truy cập từ các bài viết cha cho các bài viết con.
6. Hệ thống thiết lập các bài viết con bị mất quyền truy cập thành bài viết gốc (root) và xóa bỏ liên kết với bài viết cha đã bị xóa.
7. Hệ thống cập nhật trạng thái bài viết và sinh ra Bài viết kiến thức ở trạng thái hoạt động.

Kết quả:
- Trạng thái bài viết được cập nhật.
- Hệ thống sinh ra Bài viết kiến thức mới ở trạng trạng thái hoạt động.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Chuyển bài viết vào thùng rác

Kịch bản này mô tả quá trình chuyển một bài viết kiến thức sang trạng thái không hoạt động và đưa vào thùng rác.

1. Người dùng chọn bài viết và nhấn nút Send to Trash.
2. Hệ thống xác định các bài viết con có thể ghi được của bài viết hiện tại.
3. Hệ thống chuyển trạng thái hoạt động của bài viết hiện tại và các bài viết con có thể ghi được sang trạng thái không hoạt động.
4. Hệ thống đánh dấu bài viết hiện tại và các bài viết con có thể ghi được là cần xóa.
5. Hệ thống gửi thông báo xóa bài viết.
6. Hệ thống chuyển hướng người dùng về trang chủ hiển thị các bài viết có quyền truy cập.

Kết quả:
- Trường Hoạt động chuyển sang trạng thái không hoạt động.
- Trường Cần xóa chuyển thành True.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống gửi thông báo xóa bài viết sau khi thực hiện các bước chuyển trạng thái.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (53 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đang hoạt động | Active | - | Tùy chỉnh Xboss |
| Tiêu đề | Title | - | Tùy chỉnh Xboss |
| Thân | Body | - | Tùy chỉnh Xboss |
| Emoji | Emoji | - | Tùy chỉnh Xboss |
| Ảnh bìa bài viết | Article cover | - | Tùy chỉnh Xboss |
| URL ảnh bìa | Cover url | - | Tùy chỉnh Xboss |
| Offset dọc ảnh bìa | Cover vertical offset | - | Tùy chỉnh Xboss |
| Đã khoá | Locked | When locked, users cannot write on the body or change the title, even if they have write access on the article. | Tùy chỉnh Xboss |
| Trải hết chiều rộng | Full width | When set, the article body will take the full width available on the article page. Otherwise, the body will have large horizontal margins. | Tùy chỉnh Xboss |
| URL bài viết | Article URL | - | Tùy chỉnh Xboss |
| Quyền nội bộ | Internal Permission | Default permission for all internal users. (External users can still have access to this article if they are added to its members) | Tùy chỉnh Xboss |
| Quyền được kế thừa | Inherited Permission | - | Tùy chỉnh Xboss |
| Bài viết cha có quyền được kế thừa | Inherited Permission Parent Article | - | Tùy chỉnh Xboss |
| Thông tin thành viên | Members Information | - | Tùy chỉnh Xboss |
| Có quyền truy cập | Has Access | - | Tùy chỉnh Xboss |
| Người dùng có thể tham gia không? | Can the user join? | Has the user access to each parent from current article until its root? | Tùy chỉnh Xboss |
| Có quyền viết | Has Write Access | - | Tùy chỉnh Xboss |
| Có thể đọc | Can Read | - | Tùy chỉnh Xboss |
| Có thể sửa | Can Edit | - | Tùy chỉnh Xboss |
| Quyền của người dùng | User permission | - | Tùy chỉnh Xboss |
| Bài viết cha | Parent Article | - | Tùy chỉnh Xboss |
| Tuyến cha | Parent Path | - | Tùy chỉnh Xboss |
| Hạng mục và bài viết con | Child Articles and Items | - | Tùy chỉnh Xboss |
| Cha có phải là một hạng mục không? | Is the parent an Item? | - | Tùy chỉnh Xboss |
| Có con của hạng mục bài viết? | Has article item children? | - | Tùy chỉnh Xboss |
| Có bài viết con bình thường? | Has normal article children? | - | Tùy chỉnh Xboss |
| Huỷ đồng bộ hóa với cha | Desyncronized with parents | If set, this article won't inherit access rules from its parents anymore. | Tùy chỉnh Xboss |
| Trình tự | Sequence | The sequence is computed only among the articles that have the same parent. | Tùy chỉnh Xboss |
| Bài viết menu | Menu Article | The subject is the title of the highest parent in the article hierarchy. | Tùy chỉnh Xboss |
| Là hạng mục? | Is Item? | - | Tùy chỉnh Xboss |
| Giai đoạn hạng mục | Item Stage | - | Tùy chỉnh Xboss |
| Phần | Section | Used to categozie articles in UI, depending on their main permission definitions. | Tùy chỉnh Xboss |
| Chỉnh sửa lần cuối bởi | Last Edited by | - | Tùy chỉnh Xboss |
| Chỉnh sửa lần cuối vào | Last Edited on | - | Tùy chỉnh Xboss |
| Được yêu thích | Is Favorited | - | Tùy chỉnh Xboss |
| Trình tự yêu thích của người dùng | User Favorite Sequence | - | Tùy chỉnh Xboss |
| Bài viết yêu thích | Favorite Articles | - | Tùy chỉnh Xboss |
| #Là yêu thích | #Is Favorite | - | Tùy chỉnh Xboss |
| Có phải mọi người đều có thể xem bài viết không? | Can everyone see the Article? | - | Tùy chỉnh Xboss |
| Người dùng có thể xem bài viết không? | Can the user see the article? | - | Tùy chỉnh Xboss |
| Đã chuyển vào thùng rác | Trashed | Đánh dấu bài viết để xóa sau một số ngày nhất định. | Tùy chỉnh Xboss |
| Ngày xoá | Deletion Date | Ghi lại ngày bài viết bị xóa. | Tùy chỉnh Xboss |
| Thuộc tính hạng mục bài viết | Article Item Properties | - | Tùy chỉnh Xboss |
| Thuộc tính | Properties | - | Tùy chỉnh Xboss |
| Là mẫu | Is Template | Xác định bài viết là mẫu hay không. | Tùy chỉnh Xboss |
| Nội dung mẫu | Template Body | Nội dung của mẫu bài viết. | Tùy chỉnh Xboss |
| Danh mục mẫu | Template Category | Danh mục chứa mẫu bài viết. | Tùy chỉnh Xboss |
| Trình tự danh mục mẫu | Template Category Sequence | Thứ tự hiển thị của danh mục mẫu. | Tùy chỉnh Xboss |
| Mô tả mẫu | Template Description | Mô tả cho mẫu bài viết. | Tùy chỉnh Xboss |
| Tiêu đề mẫu | Template Title | Tiêu đề của mẫu bài viết. | Tùy chỉnh Xboss |
| Xem trước mẫu | Template Preview | Xem trước nội dung mẫu. | Tùy chỉnh Xboss |
| Trình tự mẫu | Template Sequence | Thứ tự hiển thị của mẫu bài viết. | Tùy chỉnh Xboss |
| Công ty được chia sẻ | Shared with Companies | Danh sách công ty được phép truy cập bài viết. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Tiêu đề | Người dùng nhập | - | - | Luôn sửa được |
| Thân | Người dùng nhập | gán thêm khi lưu mới | - | Khóa khi Đã khoá hoặc không Có thể sửa hoặc không Đang hoạt động |
| Emoji | Người dùng nhập | - | - | Khóa khi Đã khoá hoặc không Có thể sửa hoặc không Đang hoạt động hoặc Đã khoá hoặc không Có thể sửa |
| Ảnh bìa bài viết | Người dùng nhập | - | - | Luôn sửa được |
| URL ảnh bìa | Tự lấy | lấy từ Ảnh bìa bài viết | - | Luôn sửa được |
| Offset dọc ảnh bìa | Người dùng nhập | - | - | Luôn sửa được |
| Đã khoá | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Trải hết chiều rộng | Người dùng nhập | - | - | Luôn sửa được |
| URL bài viết | Tự tính | tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Quyền nội bộ | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Quyền được kế thừa | Tự tính | tự tính từ Bài viết cha, Quyền nội bộ (có lưu) | - | Luôn sửa được |
| Bài viết cha có quyền được kế thừa | Tự tính | tự tính từ Bài viết cha, Quyền nội bộ (có lưu) | - | Luôn sửa được |
| Thông tin thành viên | Người dùng nhập | - | - | Luôn sửa được |
| Có quyền truy cập | Tự tính | tự tính từ Uid, Quyền của người dùng | - | Luôn sửa được |
| Người dùng có thể tham gia không? | Tự tính | tự tính từ Uid, Có quyền truy cập | - | Luôn sửa được |
| Có quyền viết | Tự tính | tự tính từ Uid, Quyền của người dùng | - | Luôn sửa được |
| Có thể đọc | Tự tính | tự tính từ Uid, Có quyền truy cập | - | Luôn sửa được |
| Có thể sửa | Tự tính | tự tính từ Uid, Có quyền viết | - | Luôn sửa được |
| Quyền của người dùng | Tự tính | tự tính từ Uid, Quyền nội bộ | - | Luôn sửa được |
| Bài viết cha | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Tuyến cha | Người dùng nhập | - | - | Luôn sửa được |
| Hạng mục và bài viết con | Người dùng nhập | - | - | Luôn sửa được |
| Cha có phải là một hạng mục không? | Tự lấy | lấy từ Bài viết cha | - | Luôn sửa được |
| Có con của hạng mục bài viết? | Tự tính | tự tính từ Hạng mục và bài viết con | - | Luôn sửa được |
| Có bài viết con bình thường? | Tự tính | tự tính từ Hạng mục và bài viết con | - | Luôn sửa được |
| Huỷ đồng bộ hóa với cha | Người dùng nhập | - | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 0; gán thêm khi lưu mới | - | Luôn sửa được |
| Bài viết menu | Tự tính | tự tính từ Bài viết cha (có lưu) | - | Luôn sửa được |
| Là hạng mục? | Người dùng nhập | - | - | Luôn sửa được |
| Giai đoạn hạng mục | Tự tính | tự tính từ Bài viết cha, Là hạng mục? (có lưu) | - | Luôn sửa được |
| Phần | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Chỉnh sửa lần cuối bởi | Hệ thống điền | gán thêm khi lưu mới | - | Không sửa tay |
| Chỉnh sửa lần cuối vào | Hệ thống điền | gán thêm khi lưu mới | - | Không sửa tay |
| Được yêu thích | Tự tính | tự tính từ Uid | - | Luôn sửa được |
| Trình tự yêu thích của người dùng | Tự tính | tự tính từ Uid | - | Luôn sửa được |
| Bài viết yêu thích | Người dùng nhập | - | - | Luôn sửa được |
| #Là yêu thích | Tự tính | mặc định 0; tự tính từ Bài viết yêu thích (có lưu) | - | Luôn sửa được |
| Có phải mọi người đều có thể xem bài viết không? | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Người dùng có thể xem bài viết không? | Tự tính | tự tính từ Có phải mọi người đều có thể xem bài viết không?, Thông tin thành viên, Uid | - | Luôn sửa được |
| Đã chuyển vào thùng rác | Người dùng nhập | - | - | Luôn sửa được |
| Ngày xoá | Tự tính | tự tính từ Đã chuyển vào thùng rác, Write date | - | Luôn sửa được |
| Thuộc tính hạng mục bài viết | Người dùng nhập | - | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Là mẫu | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Nội dung mẫu | Người dùng nhập | - | - | Luôn sửa được |
| Danh mục mẫu | Tự tính | tự tính từ Bài viết cha (có lưu) | - | Luôn sửa được |
| Trình tự danh mục mẫu | Tự lấy | lấy từ Danh mục mẫu | - | Luôn sửa được |
| Mô tả mẫu | Người dùng nhập | - | - | Luôn sửa được |
| Tiêu đề mẫu | Người dùng nhập | - | - | Luôn sửa được |
| Xem trước mẫu | Tự tính | tự tính từ Nội dung mẫu | - | Luôn sửa được |
| Trình tự mẫu | Người dùng nhập | - | - | Luôn sửa được |
| Công ty được chia sẻ | Tự tính | tự tính (có lưu) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Quyền nội bộ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có thể sửa | Cho phép chỉnh sửa nội dung |
| Có thể đọc | Cho phép xem nội dung |
| Bị hạn chế | Truy cập bị giới hạn |

Giá trị của Quyền được kế thừa:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có thể sửa | Cho phép chỉnh sửa nội dung |
| Có thể đọc | Cho phép xem nội dung |
| Bị hạn chế | Truy cập bị giới hạn |

Giá trị của Quyền của người dùng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| viết | Cho phép ghi dữ liệu |
| đọc | Cho phép xem dữ liệu |
| không | Không cho phép truy cập |

Giá trị của Phần:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không gian làm việc | Dùng cho công việc chung |
| Riêng tư | Dùng cho cá nhân |
| Đã chia sẻ | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Trình tự: mặc định 0; gán thêm khi lưu mới
- #Là yêu thích: mặc định 0; tự tính từ Bài viết yêu thích (có lưu)
- Là mẫu: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Trình tự (gán thêm khi lưu mới), #Là yêu thích, Thân (gán thêm khi lưu mới), Quyền nội bộ (gán thêm khi lưu mới), Chỉnh sửa lần cuối vào (gán thêm khi lưu mới), Chỉnh sửa lần cuối bởi (gán thêm khi lưu mới), Bài viết cha (gán thêm khi lưu mới), Quyền được kế thừa, Bài viết cha có quyền được kế thừa, Bài viết menu, Giai đoạn hạng mục, Phần, Có phải mọi người đều có thể xem bài viết không?, Danh mục mẫu, Công ty được chia sẻ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Send to Trash | luôn hiện | - | Tùy chỉnh Xboss | có |
| - | ẩn khi không Được yêu thích | - | Tùy chỉnh Xboss | có |
| Restore | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Restore
- Kích hoạt: nút Restore trên Bài viết kiến thức
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra các mục con thuộc loại Bài viết con (Article Item) của bài viết cha đang bị xóa. Nếu phát hiện, hệ thống báo lỗi: "..." là một Bài viết con từ "..." và không thể được khôi phục riêng lẻ. Liên hệ với chủ sở hữu của "..." để yêu cầu khôi phục thay thế.
  2. Hệ thống xác định các bài viết con có quyền ghi và thực hiện khôi phục đồng thời với bài viết hiện tại.
  3. Hệ thống cập nhật trạng thái xóa của các bài viết cần khôi phục thành không xóa.
  4. Hệ thống thực hiện đồng bộ hóa quyền truy cập từ các bài viết cha cho các bài viết con.
  5. Hệ thống thiết lập các bài viết con bị mất quyền truy cập thành bài viết gốc (root) và xóa bỏ liên kết với bài viết cha đã bị xóa.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái bài viết được cập nhật; sinh Bài viết kiến thức ở trạng thái hoạt động; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

####  
- Kích hoạt: nút trên Bài viết kiến thức
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Kiểm tra quyền đọc của người dùng đối với bài viết.
  2. Xác định các bài viết chưa được yêu thích và các bài viết đã được yêu thích của người dùng hiện tại.
  3. Thêm các bài viết chưa được yêu thích vào danh sách yêu thích của người dùng hiện tại.
  4. Xóa các bài viết đã được yêu thích khỏi danh sách yêu thích của người dùng hiện tại.
  5. Làm mới bộ nhớ đệm để tính toán lại các trường liên quan đến yêu thích.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường trạng thái yêu thích thay đổi; không sinh chứng từ; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Send to Trash trên Bài viết kiến thức
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định các bài viết con có thể ghi được của bài viết hiện tại.
  2. Hệ thống chuyển trạng thái hoạt động của bài viết hiện tại và các bài viết con có thể ghi được sang trạng thái không hoạt động.
  3. Hệ thống đánh dấu bài viết hiện tại và các bài viết con có thể ghi được là cần xóa.
  4. Hệ thống gửi thông báo xóa bài viết.
  5. Hệ thống chuyển hướng người dùng về trang chủ hiển thị các bài viết có quyền truy cập.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường active chuyển sang trạng thái không hoạt động; trường Cần xóa chuyển thành True; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo xóa bài viết
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: nhóm quyền hệ thống. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Kiểm tra quyền cập nhật mẫu: nếu bài viết là mẫu và người dùng không thuộc nhóm hệ thống, hệ thống báo "You are not allowed to update a template."
  2. Kiểm tra quyền cập nhật loại bài viết: nếu người dùng không thuộc nhóm hệ thống và cố gắng thay đổi thuộc tính loại bài viết, hệ thống báo "You are not allowed to update the type of a article or a template."
  3. Kiểm tra quyền truy cập nội bộ: nếu người dùng không phải nội bộ và cố gắng cập nhật các trường không nằm trong danh sách cho phép của cổng thông tin, hệ thống báo "Only internal users are allowed to modify this information."
  4. Xử lý nội dung: nếu có cập nhật nội dung, hệ thống xử lý sự phân kỳ lịch sử và cập nhật ngày chỉnh sửa cuối cùng, ID người chỉnh sửa cuối cùng.
  5. Xử lý vị trí: nếu có cập nhật ID cha, hệ thống kiểm tra quyền ghi trên bài viết cha. Nếu không có quyền, hệ thống báo "You cannot move an article under %(parent_name)s as you cannot write on it"
- Dữ liệu tự lấy: ngày chỉnh sửa cuối cùng và ID người chỉnh sửa cuối cùng lấy từ hệ thống
- Kết quả: cập nhật các trường thay đổi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Kiểm tra quyền tạo mẫu: nếu người dùng không thuộc nhóm hệ thống và cố gắng tạo mẫu mới, hệ thống báo "You are not allowed to create a new template."
  2. Thiết lập giá trị mặc định:
     - Nếu không phải là mẫu và không có nội dung, hệ thống tự động tạo nội dung với tiêu đề là tên bài viết hoặc một tiêu đề trống để hỗ trợ người dùng bắt đầu viết.
     - Cập nhật ngày chỉnh sửa cuối và người chỉnh sửa cuối.
  3. Xác định thứ tự hiển thị: hệ thống tự động sắp xếp bài viết mới vào cuối danh sách con của bài viết cha, trừ khi có chỉ định thứ tự cụ thể.
  4. Xử lý quyền riêng tư: hệ thống tự động cấp quyền tạo bài viết riêng cho chính người dùng đó.
- Dữ liệu tự lấy: nội dung lấy từ tên bài viết (nếu không có nội dung)
- Kết quả: tạo mới bài viết; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Công thức:
Phần =
- workspace: Nếu bài viết thuộc không gian làm việc (không có quyền nội bộ).
- shared: Nếu bài viết không thuộc không gian làm việc và có nhiều hơn 1 thành viên có quyền truy cập.
- private: Nếu bài viết không thuộc không gian làm việc và chỉ có duy nhất 1 thành viên có quyền truy cập.

#### Công ty được chia sẻ
Công thức:
Công ty được chia sẻ = Công ty của bài viết cha.

#### Ngày xoá
Công thức:
Ngày xoá = Ngày cập nhật + Số ngày giới hạn trong thùng rác
Điều kiện:
Chỉ tính khi bài viết đã được chuyển vào thùng rác. Các bài viết khác có Ngày xoá là giá trị trống.
Số ngày giới hạn:
Lấy từ cấu hình `knowledge_article_trash_limit_days`. Nếu cấu hình không hợp lệ, hệ thống sử dụng giá trị mặc định của hệ thống.

#### #Là yêu thích
Công thức:
#Là yêu thích = Tổng số bản ghi trong danh sách yêu thích của bài viết.

#### Có bài viết con bình thường?
Công thức:
Có bài viết con bình thường? = Có nếu bài viết có ít nhất một bài viết con có thuộc tính là bài viết bình thường là `False`.

#### Có con của hạng mục bài viết?
Công thức:
Có con của hạng mục bài viết? = Có nếu bài viết có ít nhất một bài viết con có thuộc tính là bài viết bình thường là `True`.

#### Quyền được kế thừa
Công thức:
Quyền được kế thừa = Quyền nội bộ của chính bài viết đó (nếu có thiết lập).
Trường hợp biên:
Nếu bài viết có thiết lập quyền nội bộ, Quyền được kế thừa bằng Quyền nội bộ và ID cha của quyền kế thừa là giá trị trống.

#### Bài viết cha có quyền được kế thừa
Công thức:
Bài viết cha có quyền được kế thừa = Quyền nội bộ của bài viết cha (nếu có thiết lập).

#### Người dùng có thể xem bài viết không?
Công thức:
Người dùng có thể xem bài viết không? = Có nếu:
- Bài viết có thể xem bởi mọi người.
- Người dùng là thành viên của bài viết (nếu bài viết chỉ dành cho thành viên).

#### Có phải mọi người đều có thể xem bài viết không?
Công thức:
Có phải mọi người đều có thể xem bài viết không? =
- Nếu là bài viết gốc (không có bài viết cha): Giá trị là `False`.
- Nếu là bài viết con: Lấy giá trị từ bài viết gốc của nó.

#### Được yêu thích
Công thức:
Được yêu thích = Có nếu người dùng hiện tại có bản ghi trong danh sách yêu thích của bài viết.

#### Có người dùng yêu thích không?
Công thức:
Có người dùng yêu thích không? = Có nếu người dùng hiện tại có bản ghi trong danh sách yêu thích của bài viết.
Trường hợp biên:
Nếu người dùng là khách (public user), giá trị luôn là `False`.

Ví dụ minh họa:
Giả sử hệ thống cấu hình số ngày giới hạn trong thùng rác là 30 ngày.
- Bài viết A được chuyển vào thùng rác vào ngày 01/01/2023.
- Ngày xoá của bài viết A sẽ là ngày 31/01/2023.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Quyền nội bộ, Thông tin thành viên | "The article '%s' needs at least one member with 'Write' access." | [?] |
| Lưu thay đổi Bài viết cha | "Articles %s cannot be updated as this would create a recursive hierarchy." | [?] |
| Lưu thay đổi Là mẫu, Bài viết cha | ""%(article_name)s" is a template and can not be a child of an article ("%(parent_article_name)s")." | [?] |
| Lưu thay đổi Là mẫu, Bài viết cha | ""%(article_name)s" is an article and can not be a child of a template ("%(parent_article_name)s")."" | [?] |
| Lưu | "You are not allowed to delete a template." | [?] |
| Bấm nút | "You cannot add or remove this article to your favorites" | [?] |
| Bấm nút Restore | ""%(article_item_name)s" is an Article Item from "%(article_name)s" and cannot be restored on its own. Contact the owner of "%(article_name)s" to have it restored instead." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Root articles must have internal permission." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Desynchronized articles must have internal permission." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Root articles cannot be desynchronized." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Article items must have a parent." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Trashed articles must be archived." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Root templates must have a category." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Templates should have a name." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

Hệ thống quy định quyền chỉnh sửa và xóa dựa trên trạng thái hiện tại của Bài viết kiến thức.

#### Khả năng chỉnh sửa trường thông tin

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Thân | Đã khoá, không Có thể sửa, không Đang hoạt động | Không thể sửa |
| Emoji | Đã khoá, không Có thể sửa, không Đang hoạt động, Đã khoá hoặc không Có thể sửa | Không thể sửa |
| Đã khoá | Luôn khóa trên một số màn hình | Không thể sửa |
| URL bài viết | - | Không sửa tay (tự tính hoặc tự lấy) |
| Chỉnh sửa lần cuối bởi | - | Không sửa tay |
| Chỉnh sửa vừa | - | Không sửa tay |

> **Lưu ý:** Các trường URL bài viết, Chỉnh sửa lần cuối bởi và Chỉnh sửa lần cuối vào được hệ thống tự động cập nhật, người dùng không thể can thiệp trực tiếp.

#### Quy định về chỉnh sửa và xóa

Chỉnh sửa:
- Hệ thống yêu cầu ít nhất một thành viên có quyền Ghi để thực hiện thay đổi.
- Không cho phép cập nhật nếu việc thay đổi tạo ra cấu trúc phân cấp vòng lặp.
- Không cho phép cập nhật nếu vi phạm quy tắc phân cấp mẫu:
    - Bài viết mẫu không thể làm con của một bài viết khác.
    - Một bài viết không thể làm con của một bài viết mẫu.
- Người dùng không thuộc nhóm hệ thống không được phép cập nhật thông tin mẫu hoặc thay đổi loại của bài viết/mẫu.
- Đối với người dùng không thuộc nội bộ, chỉ được phép thay đổi các trường được phép nếu bài viết thuộc loại riêng tư.
- Khi cập nhật nội dung Thân, hệ thống tự động cập nhật ngày và người chỉnh sửa lần cuối.

Xóa:
- Không cho phép xóa bài viết mẫu.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Cron
Không có.

Hành động tự động
Hệ thống thực hiện hành động chuyển hướng người dùng về trang chủ của Bài viết kiến thức.

Email
Không có.

Việc cần làm
Hệ thống gửi thông báo cho người dùng khi có các thay đổi sau:
*   Tiêu đề
*   Bài viết cha
*   Bài viết menu
*   Giai đoạn hạng mục
*   Đã chuyển vào thùng rác

Ghi theo dõi trên chứng từ
Hệ thống gửi thông báo loại Thông báo tin nhắn khi có tác động phụ sau:
*   Gửi thư mời
*   Thông báo khi chuyển vào thùng rác

Điều kiện kích hoạt
Chưa xác định [?].

Bản ghi bị tác động
Chưa xác định [?].

Người nhận
Chưa xác định [?].

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện các hành động tự động liên quan đến các thực thể sau:

Giai đoạn Kiến thức
- Hệ thống tạo hoặc ghi dữ liệu vào Giai đoạn Kiến thức khi thực hiện hành động áp dụng mẫu. [Code]
- Hệ thống tạo Giai đoạn Kiến thức khi thực hiện hành động tạo các giai đoạn mặt hàng mặc định. [Code]

Chứng từ khác
- Hệ thống cập nhật dữ liệu vào Chứng từ khác khi thực hiện hành động đổ dữ liệu. [Code]

Chưa xác định [?] các bút toán kế toán, phiếu kho, dự án hoặc lương phát sinh từ các hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| - | - | - | - | - |
| Portal | có | có | có | - |
| user | có | có | có | - |
| Settings | có | có | có | có |
| Public | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; nếu người dùng thuộc nhiều nhóm, hệ thống sẽ cấp quyền dựa trên nhóm có quyền cao nhất. Quy tắc lọc bản ghi áp dụng cho mọi người dùng và yêu cầu thỏa mãn đồng thời tất cả các quy tắc. Đối với các nhóm cụ thể, chỉ cần thỏa mãn một trong các quy tắc thuộc nhóm đó.

Hệ thống hỗ trợ lọc dữ liệu theo công ty dựa trên trường công ty và quy tắc lọc theo công ty. Các trường, nút và menu sẽ bị ẩn hoặc hiển thị dựa trên nhóm người dùng được gán. Một số chức năng được thiết kế để chạy vượt phân quyền nhằm phục vụ các tác vụ hệ thống.

Vai trò quản trị hệ thống có quyền đầy đủ trên mọi bản ghi. Người dùng thông thường và khách truy cập chỉ có quyền xem các bài viết đã được công bố hoặc có quyền truy cập cụ thể. [?]

> **Lưu ý:** Các quy tắc lọc bản ghi hiện tại bao gồm việc kiểm tra quyền truy cập của người dùng, trạng thái công bố trên website và sự hiện diện trong danh sách công ty của người dùng.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Thông tin thành viên | Danh sách dòng con của chứng từ | Thành viên bài viết |
| Hạng mục và bài viết con | Danh sách dòng con của chứng từ | Bài viết kiến thức |
| Bài viết yêu thích | Danh sách dòng con của chứng từ | Bài viết yêu thích |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/knowledge_article.md](../../_tech/hanh_chinh/knowledge_article.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
