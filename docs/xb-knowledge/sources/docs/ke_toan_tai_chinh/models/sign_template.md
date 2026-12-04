---
title: Mẫu ký
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: sign.template
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Mẫu ký

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống cho phép gửi yêu cầu ký, ký ngay, chia sẻ và quản lý các yêu cầu ký qua Dashboard.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng gửi yêu cầu ký, ký ngay, chia sẻ hoặc mở yêu cầu ký qua Dashboard.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Gửi, Ký ngay, Chia sẻ và Mở yêu cầu ký hiển thị dựa trên trạng thái và số người phụ trách.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu mẫu có yêu cầu ký hoặc khi chia sẻ tài liệu có nhiều vai trò.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Mẫu ký: Nút Gửi yêu cầu ký và nút Chia sẻ hiển thị khi nào?
Cách hỏi khác: Điều kiện để hiện nút Gửi và Chia sẻ là gì?
Các nút này hiển thị khi trạng thái không phải là Đang hoạt động hoặc Số người phụ trách lớn hơn 1. Xem mục Quy trình.

#### Mẫu ký: Bấm nút Chia sẻ tài liệu bằng liên kết thì hệ thống làm gì?
Cách hỏi khác: Nút Chia sẻ tài liệu bằng liên kết có chức năng gì?; Quy trình xử lý khi bấm nút Chia sẻ là gì?
Hệ thống lọc các yêu cầu ký có trạng thái Chia sẻ và thuộc quyền sở hữu của người dùng hiện tại. Nếu không tìm thấy, hệ thống kiểm tra nếu số lượng người phụ trách trong danh sách mục ký lớn hơn 1 để tạo mới một yêu cầu ký với các thông tin từ mẫu ký hiện tại và gán người phụ trách cho vai trò tương ứng. Hệ thống sau đó mở cửa sổ mới hiển thị yêu cầu ký vừa tạo. Xem mục Nút bấm và chức năng.

#### Tại sao hệ thống báo lỗi khi xóa mẫu ký?
Cách hỏi khác: Làm sao để xóa mẫu ký khi đã có yêu cầu ký?; Lỗi xóa mẫu ký là gì?
Hệ thống báo lỗi vì mẫu ký đã có yêu cầu ký tồn tại. Thực hiện lưu trữ mẫu thay vì xóa. Xem mục Quy tắc chặn.

#### Hệ thống tự động điền những thông tin nào khi tạo mới mẫu ký?
Cách hỏi khác: Các trường mặc định khi tạo mới là gì?
Hệ thống mặc định trường Đang hoạt động là True, Người dùng yêu thích là [?], Người phụ trách và Liên kết chuyển tiếp được tính lúc tạo mới, Nhãn Liên kết là Open Link, và Người dùng được ủy quyền là [?]. Xem mục Giá trị tự động điền.

#### Mẫu ký: Nút Gửi, nút Ký ngay và nút thả xuống luôn hiển thị hay không?
Cách hỏi khác: Các nút này có điều kiện hiển thị không?
Các nút này luôn hiển thị. Xem mục Quy trình.

#### Hệ thống kiểm tra điều gì khi tạo mới mẫu ký?
Cách hỏi khác: Điều kiện bắt buộc khi tạo mới là gì?
Hệ thống kiểm tra dữ liệu file đính kèm và yêu cầu dữ liệu bắt buộc phải có trường Tên và dữ liệu file. Nếu thiếu, hệ thống sẽ báo lỗi "No attachment was provided". Xem mục Nút bấm và chức năng.

#### Mẫu ký: Các trường nào không thể chỉnh sửa thủ công?
Cách hỏi khác: Tại sao không sửa được số trang?; Trường nào bị khóa chỉnh sửa
Trường Số trang không thể chỉnh sửa thủ công vì hệ thống tự tính hoặc tự lấy giá trị. Xem mục Sửa và xóa theo trạng thái.

#### Khi tạo mới mẫu ký, các trường nào được tự động điền?
Cách hỏi khác: Các trường mặc định khi tạo mới; Tự động điền trường nào?
Các trường Đang hoạt động (mặc định True), Người dùng yêu thích (mặc định chưa xác định [?]), Người phụ trách (mặc định tính lúc tạo mới), Liên kết chuyển tiếp (mặc định tính lúc tạo mới), Nhãn Liên kết (mặc định Open Link) và Người dùng được ủy quyền (mặc định chưa xác định [?]) sẽ được tự động điền. Xem mục Giá trị tự động điền.

#### Mẫu ký: Hệ thống tự động tạo yêu cầu ký khi nào?
Cách hỏi khác: Khi nào tự tạo yêu cầu ký?; Cơ chế tự động tạo yêu cầu
Khi người dùng thực hiện hành động mở yêu cầu chữ ký chung, nếu tài liệu chỉ có một vai trò chịu trách nhiệm hoặc không có trường nào cần ký, hệ thống tự tạo mới một Yêu cầu chữ ký với trạng thái là Chia sẻ. Xem mục Liên kết phân hệ khác.

#### Ai có quyền xem và chỉnh sửa mẫu ký?
Cách hỏi khác: Phân quyền mẫu ký; Ai được quyền sửa mẫu?
Người dùng thuộc nhóm Quản trị mẫu được quyền xem, tạo, chỉnh sửa và xóa mẫu. Người dùng thuộc nhóm Người dùng mẫu được quyền tạo mẫu mới nhưng không được xem hoặc chỉnh sửa mẫu hiện có. Xem mục Phân quyền.

#### Mẫu ký: Hệ thống lấy dữ liệu gì khi tạo mới yêu cầu ký từ nút Chia sẻ?
Cách hỏi khác: Dữ liệu tự lấy từ nút Chia sẻ; Lấy thông tin gì khi chia sẻ?
Hệ thống lấy Mẫu từ ID của Mẫu ký hiện tại; Mục ký từ danh sách mục ký hiện tại, gán người phụ trách cho vai trò tương ứng (nếu không có người phụ trách thì lấy từ cấu hình mặc định); Tham chiếu từ tên Mẫu ký hiện tại. Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu: Sign ‣ Dashboard.

Các danh mục cần khai báo trước:
- Tệp đính kèm
- Người phụ trách
- Mẫu gốc

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Mẫu ký không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng thực hiện gửi yêu cầu ký thông qua nút Gửi hoặc nút Gửi yêu cầu ký.
2. Người dùng thực hiện ký ngay thông qua nút Ký ngay.
3. Người dùng thực hiện chia sẻ thông qua nút Chia sẻ.
4. Người dùng xem danh sách yêu cầu thông qua nút Mở yêu cầu.
5. Người dùng thực hiện các thao tác bổ sung thông qua nút thả xuống.

Các nút chức năng hiển thị dựa trên điều kiện sau:
- Nút Gửi, nút Ký ngay và nút thả xuống luôn hiển thị.
- Nút Mở yêu cầu luôn hiển thị.
- Nút Gửi yêu cầu ký và nút Chia sẻ hiển thị khi trạng thái không phải là Đang hoạt động hoặc Số người phụ trách lớn hơn 1.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Gửi yêu cầu ký
1. Truy cập vào Dashboard.
2. Chọn mục yêu cầu ký.
3. Nhấn nút Gửi yêu cầu ký.
4. Nhấn nút Send.
5. Hệ thống gửi yêu cầu ký.

### Ký ngay
1. Truy cập vào Dashboard.
2. Chọn mục yêu cầu ký.
3. Nhấn nút Sign Now.
4. Hệ thống thực hiện ký ngay.

### Chia sẻ yêu cầu ký
1. Truy cập vào Dashboard.
2. Chọn mục yêu cầu ký.
3. Nhấn nút Share.
4. Hệ thống thực hiện chia sẻ.

### Mở yêu cầu ký
1. Truy cập vào Dashboard.
2. Chọn mục yêu cầu ký.
3. Nhấn nút Mở yêu cầu ký.
4. Hệ thống mở yêu cầu ký.

### Xem danh sách yêu cầu
1. Truy cập vào Dashboard.
2. Nhấn nút Xem yêu cầu.
3. Hệ thống hiển thị danh sách yêu cầu.

> **Lưu ý:** Nút **Gửi yêu cầu ký**, **Mở yêu cầu ký** và **Chia sẻ** chỉ hiển thị khi trạng thái không phải là Đang hoạt động hoặc Số người phụ trách lớn hơn 1.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản chia sẻ mẫu ký qua đường liên kết

Kịch bản này áp dụng khi mẫu ký chỉ có một vai trò chịu trách nhiệm hoặc không có trường nào cần ký.

1. Người dùng chọn mẫu ký có tên là "Hợp đồng mẫu" (số liệu minh họa).
2. Người dùng nhấn nút Chia sẻ.
3. Hệ thống kiểm tra điều kiện:
   - Kiểm tra trạng thái mẫu ký không phải là Đang hoạt động.
   - Kiểm tra số người phụ trách lớn hơn 1 hoặc tài liệu không có nhiều trường cần ký bởi các vai trò khác nhau.
4. Hệ thống thực hiện các bước tự động:
   - Lọc các yêu cầu ký có trạng thái Chia sẻ thuộc quyền sở hữu của người dùng.
   - Nếu không tìm thấy, hệ thống kiểm tra số lượng người phụ trách trong danh sách mục ký.
   - Hệ thống tạo mới một yêu cầu ký với các thông tin tự động:
     - Mẫu: lấy từ ID của mẫu ký hiện tại.
     - Mục ký: lấy từ danh sách mục ký hiện tại, gán người phụ trách cho vai trò tương ứng (nếu không có người phụ trách thì lấy từ cấu hình mặc định).
     - Tham chiếu: kết hợp tên mẫu ký và chữ "Shared".
     - Trạng thái: Chia sẻ.
5. Hệ thống mở cửa sổ mới hiển thị yêu cầu ký vừa tạo.
6. Hệ thống sinh yêu cầu ký và ghi nhận bút toán Nợ/Có theo trường cấu hình.

> **Lưu ý:** Nếu tài liệu có nhiều trường cần ký bởi các vai trò khác nhau, hệ thống ngăn chặn việc chia sẻ bằng đường liên kết và yêu cầu sử dụng nút **Gửi**.

### Kịch bản tạo mới mẫu ký

Kịch bản này mô tả quá trình hệ thống xử lý khi người dùng tạo mới một mẫu ký kèm tệp đính kèm.

1. Người dùng thực hiện tạo mới mẫu ký với tên là "Đơn đề nghị" (số liệu minh họa).
2. Người dùng tải lên tệp tin và nhập thông tin vào trường Tên.
3. Hệ thống kiểm tra điều kiện:
   - Kiểm tra dữ liệu file đính kèm.
   - Kiểm tra tính hợp lệ của file PDF.
4. Hệ thống thực hiện các bước tự động:
   - Tạo mới bản ghi đính kèm từ dữ liệu file.
   - Nếu file đã được đính kèm với một bản ghi khác, hệ thống thực hiện sao chép bản ghi đính kèm đó.
   - Thiết lập mối quan hệ giữa bản ghi đính kèm và bản ghi mẫu ký.
   - Tạo bản ghi mẫu ký.
   - Cập nhật quyền đọc cho bản ghi đính kèm.
5. Hệ thống sinh bản ghi mẫu ký ở trạng thái chưa xác định [?] và ghi nhận bút toán Nợ/Có theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (22 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tệp đính kèm | Attachment | - | Tùy chỉnh Xboss |
| Tên | Name | - | Tùy chỉnh Xboss |
| Số trang | Number of pages | - | Tùy chỉnh Xboss |
| Nội dung Tệp (base64) | Datas | - | Tùy chỉnh Xboss |
| Mục chữ ký | Signature Items | - | Tùy chỉnh Xboss |
| Số người phụ trách | Responsible Count | - | Tùy chỉnh Xboss |
| Đang hoạt động | Active | - | Tùy chỉnh Xboss |
| Người dùng yêu thích | Favorited Users | - | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | - | Tùy chỉnh Xboss |
| Yêu cầu chữ ký | Signature Requests | - | Tùy chỉnh Xboss |
| Thẻ | Tags | - | Tùy chỉnh Xboss |
| Màu sắc | Color | - | Tùy chỉnh Xboss |
| Liên kết chuyển tiếp | Redirect Link | Optional link for redirection after signature | Tùy chỉnh Xboss |
| Nhãn Liên kết | Link Label | Optional text to display on the button link | Tùy chỉnh Xboss |
| Số lượng đã ký | Signed Count | - | Tùy chỉnh Xboss |
| Số lượng đang thực hiện | In Progress Count | - | Tùy chỉnh Xboss |
| Người dùng được ủy quyền | Authorized Users | - | Tùy chỉnh Xboss |
| Nhóm được ủy quyền | Authorized Groups | - | Tùy chỉnh Xboss |
| Có yêu cầu ký tên | Has Sign Requests | - | Tùy chỉnh Xboss |
| Đang chia sẻ | Is Sharing | Checked if this template has created a shared document for you | Tùy chỉnh Xboss |
| Mẫu gốc | Original Template | - | Tùy chỉnh Xboss |
| Sign Rules | Sign Rules | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tệp đính kèm | Người dùng nhập | gán thêm khi lưu mới | Luôn bắt buộc | Luôn sửa được |
| Tên | Tự lấy | lấy từ Tệp đính kèm | - | Luôn sửa được |
| Số trang | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Nội dung Tệp (base64) | Tự lấy | lấy từ Tệp đính kèm | - | Luôn sửa được |
| Mục chữ ký | Người dùng nhập | - | - | Luôn sửa được |
| Số người phụ trách | Tự tính | tự tính | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Người dùng yêu thích | Người dùng nhập | mặc định _default_favorited_ids | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Yêu cầu chữ ký | Người dùng nhập | - | - | Luôn sửa được |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Màu sắc | Người dùng nhập | - | - | Luôn sửa được |
| Liên kết chuyển tiếp | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Nhãn Liên kết | Người dùng nhập | mặc định Open Link | - | Luôn sửa được |
| Số lượng đã ký | Tự tính | tự tính | - | Luôn sửa được |
| Số lượng đang thực hiện | Tự tính | tự tính | - | Luôn sửa được |
| Người dùng được ủy quyền | Người dùng nhập | mặc định _default_favorited_ids | - | Luôn sửa được |
| Nhóm được ủy quyền | Người dùng nhập | - | - | Luôn sửa được |
| Có yêu cầu ký tên | Tự tính | tự tính từ Yêu cầu chữ ký (có lưu) | - | Luôn sửa được |
| Đang chia sẻ | Tự tính | tự tính từ Uid | - | Luôn sửa được |
| Mẫu gốc | Người dùng nhập | - | - | Luôn sửa được |
| Sign Rules | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Người dùng yêu thích: mặc định _default_favorited_ids
- Người phụ trách: mặc định tính lúc tạo mới [Code]
- Liên kết chuyển tiếp: mặc định tính lúc tạo mới [Code]
- Nhãn Liên kết: mặc định Open Link
- Người dùng được ủy quyền: mặc định _default_favorited_ids

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tệp đính kèm (gán thêm khi lưu mới), Số trang, Có yêu cầu ký tên

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| %(xb_sign.action_sign_send_request)d | luôn hiện | - | - | có |
| open_shared_sign_request | ẩn khi không Đang hoạt động hoặc Số người phụ trách > 1 | - | Tùy chỉnh Xboss | có |
| dropdown | luôn hiện | - | - | có |
| Send | luôn hiện | - | - | có |
| Sign Now | luôn hiện | - | - | có |
| Share | ẩn khi không Đang hoạt động hoặc Số người phụ trách > 1 | - | Tùy chỉnh Xboss | có |
| open_requests | luôn hiện | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Chia sẻ tài liệu bằng liên kết trên Mẫu ký
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không Đang hoạt động hoặc Số người phụ trách > 1. Thiếu thì hệ thống báo "You cannot share this document by link, because it has fields to be filled by different roles. Use Send button instead."
- Các bước xử lý:
  1. Hệ thống lọc các yêu cầu ký có trạng thái Chia sẻ và thuộc quyền sở hữu của người dùng hiện tại.
  2. Nếu không tìm thấy yêu cầu ký nào, hệ thống kiểm tra nếu số lượng người phụ trách trong danh sách mục ký lớn hơn 1.
  3. Hệ thống tạo mới một yêu cầu ký với các thông tin sau:
     - Mẫu: lấy từ ID của Mẫu ký hiện tại
     - Mục ký: lấy từ danh sách mục ký hiện tại, gán người phụ trách cho vai trò tương ứng (nếu không có người phụ trách thì lấy từ cấu hình mặc định)
     - Tham chiếu: kết hợp tên Mẫu ký và chữ "Shared"
     - Trạng thái: Chia sẻ
  4. Hệ thống mở cửa sổ mới hiển thị yêu cầu ký vừa tạo.
- Dữ liệu tự lấy: Mẫu lấy từ ID của Mẫu ký hiện tại; Mục ký lấy từ danh sách mục ký hiện tại; Tham chiếu lấy từ tên Mẫu ký hiện tại
- Kết quả: sinh yêu cầu ký ở trạng thái Chia sẻ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Phiếu yêu cầu ký trên Mẫu ký
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách các yêu cầu ký thuộc mẫu ký hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: dữ liệu bắt buộc phải có trường Tên và dữ liệu file. Thiếu thì hệ thống báo "No attachment was provided"
- Các bước xử lý:
  1. Hệ thống kiểm tra dữ liệu file đính kèm.
  2. Hệ thống tạo mới bản ghi đính kèm từ dữ liệu file.
  3. Hệ thống kiểm tra tính hợp lệ của file PDF.
  4. Nếu file đã được đính kèm với một bản ghi khác, hệ thống thực hiện sao chép bản ghi đính kèm đó.
  5. Hệ thống thiết lập mối quan hệ giữa bản ghi đính kèm và bản ghi mẫu ký.
  6. Hệ thống thực hiện tạo bản ghi mẫu ký.
  7. Hệ thống cập nhật quyền đọc cho bản ghi đính kèm.
- Dữ liệu tự lấy: không có
- Kết quả: sinh bản ghi Mẫu ký ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You can't delete a template for which signature requests exist but you can archive it instead." | [?] |
| Bấm nút open_shared_sign_request | "You cannot share this document by link, because it has fields to be filled by different roles. Use Send button instead." | [?] |
| Bấm nút Share | "You cannot share this document by link, because it has fields to be filled by different roles. Use Send button instead." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Số trang | Không sửa tay (tự tính hoặc tự lấy) | Không |
| - | - | - |

Chi tiết điều kiện:
- Số trang: Không thể chỉnh sửa thủ công vì hệ thống tự tính hoặc tự lấy giá trị. [Code]
- Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Hệ thống cho phép tạo tệp đính kèm khi thực hiện các thao tác tạo hoặc ghi dữ liệu.

Khi người dùng thực hiện hành động mở yêu cầu chữ ký chung, hệ thống kiểm tra các điều kiện sau:
- Nếu tài liệu có nhiều trường cần ký bởi các vai trò khác nhau, hệ thống ngăn chặn việc chia sẻ bằng đường liên kết và yêu cầu sử dụng nút Gửi.
- Nếu tài liệu chỉ có một vai trò chịu trách nhiệm hoặc không có trường nào cần ký, hệ thống tạo mới một Yêu cầu chữ ký với trạng thái là Chia sẻ.

Yêu cầu chữ ký được tạo mới sẽ có các thông tin sau:
- Mẫu ký: Lấy từ tài liệu hiện tại.
- Các trường cần ký trên tài liệu: Lấy từ vai trò chịu trách nhiệm của các mục ký trong tài liệu hiện tại.
- Tham chiếu: Gồm tên tài liệu và chữ Shared.
- Trạng thái: Chia sẻ.

Hệ thống cập nhật các trường cần ký trên tài liệu khi người dùng thực hiện cập nhật từ trình xem PDF.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Báo cáo Tiết kiệm sinh thái bằng chữ ký điện tử
* Đường dẫn: Mở từ mẫu ký.
* Quyền xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: HTML.
* Khổ giấy: Dựa trên cấu hình của mẫu báo cáo gửi tiền.
* In nhiều bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| sign user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị mẫu được quyền xem, tạo, chỉnh sửa và xóa mẫu. Người dùng thuộc nhóm Người dùng mẫu được quyền tạo mẫu mới nhưng không được xem hoặc chỉnh sửa mẫu hiện có.

Quy tắc lọc bản ghi áp dụng cho nhóm Người dùng mẫu cho phép xem và chỉnh sửa các mẫu mà người dùng đó được ủy quyền, thuộc nhóm của người dùng hoặc có ID người dùng trùng khớp. Các quy tắc lọc này áp dụng cho mọi người trong nhóm. Hệ thống gộp quyền truy cập mẫu theo nhóm và quy tắc lọc bản ghi. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Mẫu không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm [?]. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền [?]. Vai trò cụ thể của từng nhóm được xác định dựa trên quyền truy cập và quy tắc lọc bản ghi tương ứng.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Mục chữ ký | Danh sách dòng con của chứng từ | Các trường cần ký trên tài liệu |
| Yêu cầu chữ ký | Danh sách dòng con của chứng từ | Yêu cầu chữ ký |
| Sign Rules | Danh sách dòng con của chứng từ | Quy tắc ký |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-083 | Hệ thống kiểm tra sự tồn tại của mẫu hướng dẫn sử dụng cho việc ký duyệt mẫu, nếu không tìm thấy mẫu này thì hiển thị thông báo yêu cầu tải lên tệp PDF. | Thay đổi hành vi chuẩn của Odoo gây khó nâng cấp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_template.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý ngoại lệ cho trường hợp không có dữ liệu mẫu. |
| HT-KT-084 | Trường Số trang không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_template.md#trường) | Giữ nguyên vì đây là trường tính toán và lưu trữ dữ liệu nội bộ. |
| HT-KT-085 | Trường Yêu cầu ký kết không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị cho người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_template.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc tính toán. |
| HT-KT-086 | Trường Có yêu cầu ký không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy trạng thái này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_template.md#trường) | Giữ nguyên vì trường này được tính toán tự động và phục vụ cho các logic xử lý hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/sign_template.md](../../_tech/ke_toan_tai_chinh/sign_template.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
