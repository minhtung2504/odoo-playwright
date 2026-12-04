---
title: survey.user_input.line
linh_vuc: -
loai: chung_tu
model: survey.user_input.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# survey.user_input.line

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống lưu trữ thông tin phản hồi của người dùng cho từng mục khảo sát.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng nhập dữ liệu vào các dòng khảo sát và hệ thống lưu trữ thông tin phản hồi.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Skipped và Answer Type cùng lúc.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### survey.user_input.line: Dòng câu trả lời chi tiết: Nếu trường Điểm số câu trả lời không có giá trị khi cập nhật thì hệ thống xử lý thế nào?
Cách hỏi khác: Điểm số câu trả lời trống thì sao; Tự động lấy điểm số
Hệ thống tự động lấy giá trị từ hàm tính toán điểm số câu trả lời. Xem mục Sửa và xóa theo trạng thái.

#### survey.user_input.line: Dòng câu trả lời chi tiết: Có thể xóa hoặc sửa đổi bản ghi trong trường hợp nào?
Cách hỏi khác: Khi nào được sửa xóa; Điều kiện sửa xóa
Việc xóa hoặc sửa đổi tùy thuộc vào trạng thái khóa của màn hình cụ thể. Xem mục Sửa và xóa theo trạng thái.

#### survey.user_input.line: Dòng câu trả lời chi tiết: Người dùng thuộc nhóm Nhân viên khảo sát có quyền gì?
Cách hỏi khác: Quyền của Nhân viên khảo sát; Nhân viên khảo sát được làm gì
Người dùng thuộc nhóm Nhân viên khảo sát có quyền xem tất cả bản ghi nhưng chỉ được tạo, chỉnh sửa và xóa các bản ghi liên kết với khảo sát do chính họ tạo ra. Xem mục Phân quyền.

#### survey.user_input.line: Dòng câu trả lời chi tiết: Làm thế nào để tạo mới một bản ghi câu trả lời chi tiết?
Cách hỏi khác: Cách tạo mới bản ghi; Các bước tạo mới
Người dùng truy cập menu Detailed Answers, nhấn nút tạo mới, nhập thông tin vào các trường User Input và Question, sau đó nhấn nút lưu. Xem mục Hướng dẫn thao tác.

#### survey.user_input.line: Bản ghi khảo sát: Ai có quyền tạo và chỉnh sửa bản ghi khảo sát?
Cách hỏi khác: Ai được quyền sửa khảo sát?; Phân quyền khảo sát như thế nào?
Người dùng thuộc nhóm Quản trị khảo sát có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Nhân viên khảo sát có quyền xem tất cả bản ghi nhưng chỉ được tạo, chỉnh sửa và xóa các bản ghi liên kết với khảo sát do chính họ tạo ra. Xem mục Phân quyền.

#### survey.user_input.line: Bản ghi khảo sát: Hệ thống có tự động điền thông tin nào cho người dùng không?
Cách hỏi khác: Có trường nào tự động điền không?; Thông tin nào tự động lấy từ hệ thống?
Không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Surveys ‣ Questions & Answers ‣ Detailed Answers.

Các danh mục cần khai báo trước:
- User Input
- Survey
- Question
- Suggested answer
- Row answer
- State
- Country

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Người dùng nhập dữ liệu vào các dòng khảo sát.
- Hệ thống lưu trữ thông tin phản hồi của người dùng cho từng mục khảo sát.

## Hướng dẫn thao tác

1. Truy cập menu Detailed Answers.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào các trường User Input và Question.
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới bản ghi với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản nhập phản hồi khảo sát
Người dùng thực hiện nhập thông tin vào các dòng khảo sát để hoàn tất việc thu thập ý kiến.

1. Người dùng nhập dữ liệu vào các dòng khảo sát.
2. Hệ thống lưu trữ thông tin phản hồi của người dùng cho từng mục khảo sát.

Số liệu minh họa:
- Nội dung phản hồi: "Dịch vụ tốt"
- Trạng thái: Hệ thống lưu trữ thông tin phản hồi sau khi người dùng nhập dữ liệu.

Chứng từ được sinh:
- Hệ thống lưu trữ thông tin phản hồi cho từng mục khảo sát.

Bút toán:
- Không có bút toán phát sinh.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (40 trường); 3 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| User Input | User Input | Chọn dữ liệu đầu vào của người dùng. | Chuẩn Odoo |
| Survey | Survey | Chọn khảo sát liên quan. | Chuẩn Odoo |
| Question | Question | Chọn câu hỏi khảo sát. | Chuẩn Odoo |
| Skipped | Skipped | Đánh dấu câu hỏi bị bỏ qua. | Chuẩn Odoo |
| Answer Type | Answer Type | Chọn loại câu trả lời. | Chuẩn bị ghi đè |
| Text answer | Text answer | Nhập câu trả lời dạng văn bản ngắn. | Chuẩn Odoo |
| Numerical answer | Numerical answer | Nhập câu trả lời dạng số. | Chuẩn Odoo |
| Date answer | Date answer | Nhập câu trả lời dạng ngày. | Chuẩn Odoo |
| Datetime answer | Datetime answer | Nhập câu trả lời dạng ngày giờ. | Chuẩn Odoo |
| Free Text answer | Free Text answer | Nhập câu trả lời dạng văn bản dài. | Chuẩn Odoo |
| Suggested answer | Suggested answer | Chọn câu trả lời gợi ý. | Chuẩn Odoo |
| Row answer | Row answer | Chọn hàng trong bảng đáp án. | Chuẩn Odoo |
| Score | Score | Nhập điểm số cho câu trả lời. | Chuẩn Odoo |
| Color | Color | Nhập mã màu sắc. | Tùy chỉnh Xboss |
| E-mail | E-mail | Nhập địa chỉ email. | Tùy chỉnh Xboss |
| URL | URL | Nhập đường dẫn URL. | Tùy chỉnh Xboss |
| Time | Time | Nhập thời gian. | Tùy chỉnh Xboss |
| Range | Range | Nhập phạm vi giá trị. | Tùy chỉnh Xboss |
| Week | Week | Nhập thông tin tuần. | Tùy chỉnh Xboss |
| Month | Month | Nhập thông tin tháng. | Tùy chỉnh Xboss |
| Password | Password | Nhập mật khẩu. | Tùy chỉnh Xboss |
| File | File | Đính kèm tệp tin. | Tùy chỉnh Xboss |
| File Name | File Name | Nhập tên tệp tin. | Tùy chỉnh Xboss |
| Signature | Signature | Đính kèm chữ ký. | Tùy chỉnh Xboss |
| Signature src | Signature src | Nhập nguồn chữ ký. | Tùy chỉnh Xboss |
| Many2one | Many2one | Nhập dữ liệu liên kết đơn. | Tùy chỉnh Xboss |
| Many2many | Many2many | Nhập dữ liệu liên kết nhiều. | Tùy chỉnh Xboss |
| Value Ans Sh Street | Value Ans Sh Street | Nhập tên đường. | Tùy chỉnh Xboss |
| Value Ans Sh Street2 | Value Ans Sh Street2 | Nhập tên đường bổ sung. | Tùy chỉnh Xboss |
| Value Ans Sh Zip | Value Ans Sh Zip | Nhập mã bưu điện. | Tùy chỉnh Xboss |
| Value Ans Sh City | Value Ans Sh City | Nhập tên thành phố. | Tùy chỉnh Xboss |
| State | State | Chọn tiểu bang. | Tùy chỉnh Xboss |
| Country | Country | Chọn quốc gia. | Tùy chỉnh Xboss |
| Address | Address | Nhập địa chỉ chi tiết. | Tùy chỉnh Xboss |
| Identification token | Identification token | Nhập mã định danh. | Tùy chỉnh Xboss |
| QR Code | QR Code | Nhập mã QR. | Tùy chỉnh Xboss |
| Barcode | Barcode | Nhập mã vạch. | Tùy chỉnh Xboss |
| Latitude | Latitude | Nhập vĩ độ. | Tùy chỉnh Xboss |
| Longitude | Longitude | Nhập kinh độ. | Tùy chỉnh Xboss |
| Location | Location | Nhập vị trí. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| User Input | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Survey | Tự lấy | lấy từ User Input | - | Luôn sửa được |
| Question | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Skipped | Người dùng nhập | - | - | Luôn sửa được |
| Answer Type | Người dùng nhập | - | - | Luôn sửa được |
| Text answer | Người dùng nhập | - | - | Luôn sửa được |
| Numerical answer | Người dùng nhập | - | - | Luôn sửa được |
| Date answer | Người dùng nhập | - | - | Luôn sửa được |
| Datetime answer | Người dùng nhập | - | - | Luôn sửa được |
| Free Text answer | Người dùng nhập | - | - | Luôn sửa được |
| Suggested answer | Người dùng nhập | - | - | Luôn sửa được |
| Row answer | Người dùng nhập | - | - | Luôn sửa được |
| Score | Người dùng nhập | - | - | Luôn sửa được |
| Color | Người dùng nhập | - | - | Luôn sửa được |
| E-mail | Người dùng nhập | - | - | Luôn sửa được |
| URL | Người dùng nhập | - | - | Luôn sửa được |
| Time | Người dùng nhập | - | - | Luôn sửa được |
| Range | Người dùng nhập | - | - | Luôn sửa được |
| Week | Người dùng nhập | - | - | Luôn sửa được |
| Month | Người dùng nhập | - | - | Luôn sửa được |
| Password | Người dùng nhập | - | - | Luôn sửa được |
| File | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| File Name | Người dùng nhập | - | - | Luôn sửa được |
| Signature | Người dùng nhập | - | - | Luôn sửa được |
| Signature src | Người dùng nhập | - | - | Luôn sửa được |
| Many2one | Người dùng nhập | - | - | Luôn sửa được |
| Many2many | Người dùng nhập | - | - | Luôn sửa được |
| Value Ans Sh Street | Người dùng nhập | - | - | Luôn sửa được |
| Value Ans Sh Street2 | Người dùng nhập | - | - | Luôn sửa được |
| Value Ans Sh Zip | Người dùng nhập | - | - | Luôn sửa được |
| Value Ans Sh City | Người dùng nhập | - | - | Luôn sửa được |
| State | Người dùng nhập | - | - | Luôn sửa được |
| Country | Người dùng nhập | - | - | Luôn sửa được |
| Address | Người dùng nhập | - | - | Luôn sửa được |
| Identification token | Tự lấy | lấy từ User Input | - | Khóa khi luôn khóa trên một số màn hình |
| QR Code | Người dùng nhập | - | - | Luôn sửa được |
| Barcode | Người dùng nhập | - | - | Luôn sửa được |
| Latitude | Người dùng nhập | - | - | Luôn sửa được |
| Longitude | Người dùng nhập | - | - | Luôn sửa được |
| Location | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Answer Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Free Text | - |
| Text | - |
| Number | - |
| Date | - |
| Datetime | - |
| Suggestion | - |
| QR Code | - |
| Barcode | - |
| Location | - |

## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Skipped, Answer Type | "A question is either skipped, either answered. Not both." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| File | Khóa khi luôn khóa trên một số màn hình |
| Identification token | Khóa khi luôn khóa trên một số màn hình |

Thêm và xóa
Hệ thống kiểm tra loại câu trả lời. Một câu hỏi chỉ có thể ở trạng thái bỏ qua hoặc đã trả lời, không được ở cả hai trạng thái cùng lúc.

Xóa chứng từ
Hệ thống cho phép ghi dữ liệu vào các dòng dựa trên các giá trị hiện có. Khi cập nhật, nếu trường Điểm số câu trả lời không có giá trị, hệ thống sẽ tự động lấy giá trị từ hàm tính toán điểm số câu trả lời.

> **Lưu ý:** Việc xóa hoặc sửa đổi tùy thuộc vào trạng thái khóa của màn hình cụ thể.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| - | - | - | - | - |
| user | - | - | - | - |
| survey user | có | - | - | - |
| survey manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị khảo sát có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Nhân viên khảo sát có quyền xem tất cả bản ghi nhưng chỉ được tạo, chỉnh sửa và xóa các bản ghi liên kết với khảo sát do chính họ tạo ra.

Quy tắc lọc bản ghi áp dụng cho cả hệ thống. Đối với các nhóm có nhiều quy tắc, hệ thống chỉ yêu cầu thỏa mãn một quy tắc. Các quy tắc toàn cục yêu cầu phải thỏa mãn đồng thời tất cả điều kiện. Bản ghi khảo sát không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm quyền của người dùng. Hệ thống hỗ trợ thực thi các chức năng vượt phân quyền khi cần thiết.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-063 | Trường Signature src không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_user_input_line.md#trường) | Giữ nguyên. |
| HT-NS-064 | Trường Địa chỉ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_user_input_line.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/survey_user_input_line.md](../../_tech/nhan_su_luong/survey_user_input_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
