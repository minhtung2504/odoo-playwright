---
title: Yêu cầu phản hồi để đánh giá
linh_vuc: Nhân sự & Lương
loai: wizard
model: appraisal.ask.feedback
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Yêu cầu phản hồi để đánh giá

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Yêu cầu phản hồi để đánh giá: Nhấn nút Save as new template thì hệ thống xử lý như thế nào?
Cách hỏi khác: Nút Save as new template làm gì?; bấm Save as new template thì hệ thống làm gì?
Hệ thống lấy tên mẫu là "Appraisal: Ask Feedback new template", lấy tiêu đề từ trường Chủ đề và nội dung từ trường Nội dung để tạo mẫu thư mới. Hệ thống kiểm tra các Tệp đính kèm của chứng từ hiện tại, lọc các Tệp đính kèm thuộc sở hữu của người dùng hiện tại để cập nhật mẫu thư mới làm mẫu cho các Tệp đính kèm này. Hệ thống gán Tệp đính kèm vào mẫu thư mới, cập nhật trường Mẫu thư trên chứng từ hiện tại với ID của mẫu vừa tạo và mở cửa sổ hiển thị mẫu thư mới vừa tạo.
Xem mục Nút bấm và chức năng.

#### Yêu cầu phản hồi để đánh giá: Tại sao không thể gửi yêu cầu nếu chưa điền các trường bắt buộc?
Cách hỏi khác: Tại sao không gửi được?; thiếu thông tin bắt buộc thì sao?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Yêu cầu phản hồi để đánh giá: Nếu bấm nút Send thì hệ thống có gửi email không?
Cách hỏi khác: Nút Send có gửi email không?; bấm Send có gửi mail không?
Có, hệ thống gửi email cho từng nhân viên kèm theo đường dẫn khảo sát.
Xem mục Nút bấm và chức năng.

#### Yêu cầu phản hồi để đánh giá: Khi bấm nút Save as new template, hệ thống có tự động điền trường nào không?
Cách hỏi khác: Nút Save as new template có tự điền gì không?; bấm Save as new template có tự điền trường nào?
Hệ thống ghi Tệp đính kèm.
Xem mục Giá trị tự động điền.

#### Yêu cầu phản hồi để đánh giá: Khi đổi trường Đánh giá thì hệ thống tự điền gì?
Cách hỏi khác: Đổi Đánh giá thì hệ thống điền gì?; đổi Đánh giá thì tự điền gì?
Hệ thống điền Người nhận.
Xem mục Giá trị tự động điền.

#### Yêu cầu phản hồi để đánh giá: Khi đổi trường Mẫu mail thì hệ thống tự điền gì?
Cách hỏi khác: Đổi Mẫu mail thì hệ ứng điền gì?; đổi Mẫu mail thì tự điền gì?
Hệ thống điền Tệp đính kèm.
Xem mục Giá trị tự điền.

#### Yêu cầu phản hồi để đánh giá: Khi nhấn nút Save as new template hệ thống lấy dữ liệu từ đâu?
Cách hỏi khác: Nút Lưu làm mẫu lấy dữ liệu từ đâu?; Lưu mẫu mới lấy thông tin từ đâu?
Hệ thống lấy tên mẫu là "Appraisal: Ask Feedback new template". Hệ thống lấy tiêu đề từ trường Chủ đề và nội dung từ trường Nội dung. Hệ thống kiểm tra và lọc các Tệp đính kèm thuộc sở hữu của người dùng hiện tại để cập nhật vào mẫu mới. Xem mục Nút bấm và chức năng.

#### Yêu cầu phản hồi để đánh giá: Khi nhấn nút Send hệ thống có gửi thông báo hay nhắc nhở không?
Cách hỏi khác: Hệ thống có gửi email không?; Có nhắc nhở nhân viên không?
Hệ thống gửi email cho từng nhân viên kèm theo đường dẫn khảo sát. Hệ thống tạo hoạt động nhắc nhở cho nhân viên thuộc nhóm người dùng khảo sát để điền phản hồi trước thời hạn. Xem mục Nút bấm và chức năng.

#### Yêu cầu phản hồi để đánh giá: Khi nhấn nút Save as new template hệ thống có sao chép tệp đính kèm không?
Cách hỏi khác: Tệp đính kèm có được sao chép không?; Lưu mẫu có kèm tệp không?
Hệ thống sao chép các tệp đính kèm từ bản ghi hiện tại sang mẫu mới nếu tệp đó thuộc quyền sở hữu của người dùng hiện tại. Hệ thống chỉ sao chép tệp đính kèm nếu người tạo tệp trùng với người dùng đang thực hiện thao tác. Xem mục Liên kết phân hệ khác.

#### Y yêu cầu phản hồi để đánh giá: Các trường nào là bắt buộc phải điền khi tạo mới?
Cách hỏi khác: Cần điền những trường nào?; Trường bắt buộc là gì?
Các trường Tác giả, Mẫu khảo sát, Người nhận, Hạn trả lời là bắt buộc phải điền. Xem mục Hướng dẫn thao tác.

#### Yêu cầu phản hồi để đánh giá: Khi đổi trường Đánh giá hệ thống tự động điền gì?
Cách hỏi khác: Đổi Đánh giá thì hiện gì?; Đánh giá thay đổi thì trường nào tự điền?
Khi đổi Đánh giá, hệ thống điền Người nhận. Xem mục Giá trị tự động điền.

#### Yêu cầu phản hồi để đánh giá: Khi đổi trường Mẫu mail hệ thống tự điền gì?
Cách hỏi khác: Đổi Mẫu mail thì gì tự điền?; Mẫu mail thay đổi thì trường nào tự điền?
Khi đổi Mẫu mail, hệ thống điền Tệp đính kèm. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có đường dẫn menu mở chứng từ.
Không có danh mục cần khai báo trước.
Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái.

### Quy trình thực hiện
Các bước chính của chức năng:
1. Tạo yêu cầu phản hồi mới.
2. Nhấn nút Send để gửi yêu cầu.
3. Nhấn nút Save as new template để lưu yêu cầu thành mẫu mới.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn nút Send.
2. Nhập các thông tin bắt buộc: Tác giả, Mẫu khảo sát, Người nhận, Hạn trả lời.
3. Nhấn nút Save as new template để lưu mẫu mới. Hệ thống sẽ thiết lập trường Tệp đính kèm dựa trên dữ liệu hiện tại.
4. Kết quả: Hệ thống tạo mới mẫu khảo sát với các thông tin đã nhập.

> **Lưu ý:** Các trường **Tác giả**, **Mẫu khảo sát**, **Người nhận**, **Hạn trả lời** là bắt buộc phải điền.

## Kịch bản minh họa

Người dùng thực hiện gửi yêu cầu phản hồi cho nhân viên dựa trên mẫu khảo sát hiện có.
1. Người dùng nhấn nút Send trên chứng từ.
2. Hệ thống xác định danh sách nhân viên cần gửi phản hồi dựa trên thông tin nhân viên và các phản hồi hiện có của khảo sát.
3. Hệ thống lấy dữ liệu từ các câu hỏi trong mẫu khảo sát, bao gồm việc kiểm tra các chỉ số trong khoảng thời gian quy định từ ngày bắt đầu đến ngày kết thúc.
4. Hệ thống tạo các bản ghi phản hồi mới cho nhân viên.
5. Hệ thống gửi email cho từng nhân viên kèm theo đường dẫn khảo sát.
6. Hệ thống tạo hoạt động nhắc nhở cho nhân viên thuộc nhóm người dùng khảo sát để điền phản hồi trước thời hạn.
7. Hệ thống cập nhật danh sách phản hồi của nhân viên và mẫu khảo sát vào chứng từ.
8. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

Ví dụ (số liệu minh họa):
Nhấn nút Send -> Hệ thống gửi email và tạo hoạt động nhắc nhở cho nhân viên.

#### Lưu yêu cầu thành mẫu mới
Người dùng lưu yêu cầu phản hồi hiện tại thành một mẫu thư mới để sử dụng cho các lần sau.
1. Người dùng nhấn nút Save as new template trên chứng từ.
2. Hệ thống lấy tên mẫu là "Appraisal: Ask Feedback new template".
3. Hệ thống lấy tiêu đề từ trường Chủ đề và nội dung từ trường Nội dung của bản ghi hiện tại.
4. Hệ thống tạo mẫu thư mới với các thông tin trên.
5. Hệ thống kiểm tra các Tệp đính kèm của chứng từ hiện tại.
6. Hệ thống lọc các Tệp đính kèm thuộc sở hữu của người dùng hiện tại.
7. Hệ thống cập nhật mẫu thư mới làm mẫu cho các Tệp đính kèm này.
8. Hệ thống gán Tệp đính kèm vào mẫu thư mới.
9. Hệ thống cập nhật trường Mẫu thư trên chứng từ hiện tại với ID của mẫu vừa tạo.
10. Hệ thống mở cửa sổ hiển thị mẫu thư mới vừa tạo.
11. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

> **Lưu ý:** Hệ thống chỉ sao chép tệp đính kèm nếu người tạo tệp trùng với người dùng đang thực hiện thao tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đánh giá | Appraisal Id | Chọn đánh giá cho quy trình. | Tùy chỉnh Xboss |
| Nhân viên đánh giá | Appraisal Employee | - | Tùy chỉnh Xboss |
| Mẫu mail | Template Id | Chọn mẫu thư điện tử. | Tùy chỉnh Xboss |
| Tệp đính kèm | Attachments | Đính kèm các tệp tin liên quan. | Tùy chỉnh Xboss |
| Tác giả | Author | Người tạo lập bản ghi. | Tùy chỉnh Xboss |
| Mẫu khảo sát | Survey Template Id | Chọn mẫu khảo sát. | Tùy chỉnh Xboss |
| Người nhận | Recipients | Danh sách người nhận. | Tùy chỉnh Xboss |
| Hạn trả lời | Answer Deadline | Ngày hết hạn trả lời. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đánh giá | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Nhân viên đánh giá | Tự lấy | lấy từ Đánh giá | - | Luôn sửa được |
| Mẫu mail | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tệp đính kèm | Người dùng nhập | điền khi đổi Mẫu mail | - | Luôn sửa được |
| Tác giả | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Mẫu khảo sát | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |
| Người nhận | Người dùng nhập | điền khi đổi Đánh giá; điền khi đổi Người nhận | Luôn bắt buộc | Luôn sửa được |
| Hạn trả lời | Tự tính | tự tính (có lưu) | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đánh giá: mặc định tính lúc tạo mới [Code]
- Mẫu mail: mặc định tính lúc tạo mới [Code]
- Tác giả: mặc định tính lúc tạo mới [Code]
- Mẫu khảo sát: tự điền lúc tạo mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Đánh giá: hệ thống điền Người nhận
- Khi đổi Mẫu mail: hệ thống điền Tệp đính kèm

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Hạn trả lời

Khi bấm nút:
- Save as new template: ghi Tệp đính kèm

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Send | luôn hiện | - | Tùy chỉnh Xboss | có |
| Save as new template | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Save as new template
- Kích hoạt: nút Save as new template trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy tên mẫu là "Appraisal: Ask Feedback new template"
  2. Hệ thống lấy tiêu đề từ trường Chủ đề
  3. Hệ thống lấy nội dung từ trường Nội dung
  4. Hệ thống tạo mẫu thư mới với các thông tin trên
  5. Hệ thống kiểm tra các Tệp đính kèm của chứng từ hiện tại
  6. Hệ thống lọc các Tệp đính kèm thuộc sở hữu của người dùng hiện tại
  7. Hệ thống cập nhật mẫu thư mới làm mẫu cho các Tệp đính kèm này
  8. Hệ thống gán Tệp đính kèm vào mẫu thư mới
  9. Hệ thống cập nhật trường Mẫu thư trên chứng từ hiện tại với ID của mẫu vừa tạo
  10. Hệ thống mở cửa sổ hiển thị mẫu thư mới vừa tạo
- Dữ liệu tự lấy: Chủ đề lấy từ Chủ đề; Nội dung lấy từ Nội dung
- Kết quả: Mẫu thư được tạo mới; sinh mẫu thư ở trạng thái mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Send
- Kích hoạt: nút Send trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định danh sách nhân viên cần gửi phản hồi dựa trên thông tin nhân viên và các phản hồi hiện có của khảo sát.
  2. Hệ thống lấy dữ liệu từ các câu hỏi trong mẫu khảo sát, bao gồm việc kiểm tra các chỉ số trong khoảng thời gian quy định từ ngày bắt đầu đến ngày kết thúc.
  3. Hệ thống tạo các bản ghi phản hồi mới cho nhân viên.
  4. Hệ thống gửi email cho từng nhân viên kèm theo đường dẫn khảo sát.
  5. Hệ thống tạo hoạt động nhắc nhở cho nhân viên thuộc nhóm người dùng khảo sát để điền phản hồi trước thời hạn.
  6. Hệ thống cập nhật danh sách phản hồi của nhân viên và mẫu khảo sát vào chứng từ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: gửi email; tạo hoạt động nhắc nhở trên hệ thống
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Nhấn nút Send -> Hệ thống gửi email và tạo hoạt động nhắc nhở cho nhân viên.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ
Chưa xác định [?]

Xóa chứng từ
Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi người dùng nhấn nút Lưu làm mẫu, hệ thống tạo mới một mẫu thư mới với tên là Appraisal: Ask Feedback new template.

Hệ thống thực hiện các hành động sau:
1. Lấy thông tin Tiêu đề và Nội dung từ bản ghi hiện tại để điền vào mẫu mới.
2. Gán mẫu mới vào trường Mẫu của bản ghi hiện tại.
3. Sao chép các tệp đính kèm từ bản ghi hiện tại sang mẫu mới nếu tệp đó thuộc quyền sở hữu của người dùng hiện tại.

> **Lưu ý:** Hệ thống chỉ sao chép tệp đính kèm nếu người tạo tệp trùng với người dùng đang thực hiện thao tác.

Chưa xác định [?] các hành động liên quan đến kế toán, kho, dự án hoặc lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm người dùng cơ bản có quyền xem, tạo và chỉnh sửa các bản ghi khảo sát phản hồi. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng được gán. Một số chức năng như gửi thư, lưu mẫu và chuẩn bị câu trả lời được thực hiện vượt phân quyền để đảm bảo luồng nghiệp vụ. Các quyền cụ thể cho từng vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-082 | Hệ thống sử dụng quyền hệ thống để lấy dữ liệu từ mẫu khảo sát và hiển thị nội dung trên phiếu phản hồi. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/appraisal_ask_feedback.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-083 | Hệ thống kiểm tra và loại bỏ các câu trả lời khảo sát đã tồn tại trước khi tạo mới cho nhân viên. | Đảm bảo không tạo trùng lặp câu trả lời khảo sát cho cùng một nhân viên. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/appraisal_ask_feedback.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì logic xử lý trùng lặp là cần thiết cho quy trình khảo sát. |
| HT-NS-084 | Hệ thống sử dụng quyền hệ thống để truy vấn nhật ký kiểm soát nhằm tính toán điểm số cho các câu hỏi khảo sát có loại hình chỉ số. | Việc sử dụng quyền hệ thống đảm bảo truy cập được dữ liệu nhật ký kiểm soát mà người dùng thông thường không có quyền xem. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/appraisal_ask_feedback.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là yêu cầu nghiệp vụ để lấy dữ liệu từ nhật ký kiểm soát. |
| HT-NS-085 | Hệ thống sử dụng quyền hệ thống để gửi thông báo phản hồi khảo sát đánh giá. | Việc sử dụng quyền hệ thống đảm bảo việc gửi email thông báo được thực hiện thành công ngay cả khi người dùng không có quyền truy cập trực tiếp vào các bản ghi liên quan. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/appraisal_ask_feedback.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/appraisal_ask_feedback.md](../../_tech/nhan_su_luong/appraisal_ask_feedback.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
