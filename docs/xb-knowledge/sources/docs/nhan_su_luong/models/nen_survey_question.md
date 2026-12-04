---
title: Câu hỏi khảo sát
linh_vuc: -
loai: chung_tu
model: survey.question
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Câu hỏi khảo sát

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Câu hỏi khảo sát không có trường trạng thái.
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Chọn loại câu hỏi và nhấn nút Lưu lựa chọn để lưu thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Lưu lựa chọn
- [Chặn chính](#quy-tắc-chặn): Question type should be empty for these pages: %s
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Câu hỏi khảo sát: Hệ thống báo lỗi gì khi lưu thay đổi cho một trang cụ thể?
Cách hỏi khác: Lỗi khi lưu trang; Tại sao không lưu được trang?
Hệ thống hiển thị thông báo "Question type should be empty for these pages: %s". Xem mục Quy tắc chặn.

#### Câu hỏi khảo sát: Có thể sửa các trường Cách tính điểm hoặc Lựa chọn câu hỏi không?
Cách hỏi khác: Có sửa được Cách tính điểm không?; Sửa Lựa chọn câu hỏi
Không. Các trường này không cho phép sửa tay vì hệ thống tự tính hoặc tự lấy. Xem mục Sửa và xóa theo trạng thái.

#### Câu hỏi khảo sát: Hệ thống có cho phép xóa dữ liệu khi đang thực hiện các thao tác liên quan đến loại câu hỏi cho các trang cụ thể không?
Cách hỏi khác: Có xóa được dữ liệu không?; Xóa dữ liệu khi chọn loại câu hỏi
Hệ thống không cho phép xóa hoặc sửa dữ liệu trong trường hợp này. Hệ thống hiển thị thông báo "Question type should be empty for these pages: %s". Xem mục Sửa và xóa theo trạng thái.

#### Câu hỏi khảo sát: Các trường nào sẽ được hệ thống tự động điền khi thay đổi Loại câu hỏi?
Cách hỏi khác: Đổi Loại câu hỏi thì hệ thống điền gì?; Tự động điền khi đổi Loại câu hỏi
Hệ thống tự điền các trường: **Độ dài văn bản tối thiểu**, **Độ dài văn bản tối đa**, **Giá trị tối thiểu**, **Giá trị tối đa**, **Dữ liệu phải là một email hợp lệ**, **Ngày lớn nhất**, **Maximum Datetime**, **Ngày nhỏ nhất**, **Minimum Datetime**. Xem mục Giá trị tự động điền.

#### Câu hỏi khảo sát: Có thể xóa chứng từ khảo sát không?
Cách hỏi khác: Cách xóa chứng từ; Xóa chứng từ như thế nào?
Chưa xác định [?].
Xem mục Các trường.

#### Câu hỏi khảo sát: Các trường nào tự động điền khi thay đổi Loại câu hỏi?
Cách hỏi khác: Đổi loại câu hỏi thì hệ thống tự điền gì?; Khi đổi Loại câu hỏi có trường nào tự cập nhật không?
Hệ thống tự điền các trường Độ dài văn bản tối thiểu, Độ dài văn bản tối đa, Giá trị tối thiểu, Giá trị tối đa, Dữ liệu phải là một email hợp lệ, Ngày lớn nhất, Maximum Datetime, Ngày nhỏ nhất và Minimum Datetime. Xem mục Giá trị tự động điền.

#### Câu hỏi khảo sát: Ai có quyền tạo và sửa câu hỏi khảo sát?
Cách hỏi khác: Ai được phép tạo câu hỏi?; Quyền hạn của người dùng khảo sát là gì?
Nhóm Quản trị viên khảo sát có quyền xem, tạo, sửa và xóa toàn bộ câu hỏi khảo sát. Nhóm Người dùng khảo sát có quyền xem toàn bộ câu hỏi nhưng chỉ được tạo, sửa và xóa các câu hỏi liên kết với khảo sát do chính họ tạo. Nhóm Quản trị viên đánh giá có quyền xem, tạo, sửa và xóa các câu hỏi thuộc loại đánh giá. Người dùng cơ bản có quyền xem các câu hỏi thuộc loại đánh giá. Xem mục Phân quyền.

#### Câu hỏi khảo sát: Có thể sửa các trường Cách tính điểm và Lựa chọn câu hỏi không?
Cách hỏi khác: Cách tính điểm có sửa được không?; Lựa chọn câu hỏi có cho phép sửa tay không?
Không. Các trường này không cho sửa tay vì hệ thống tự tính hoặc tự lấy. Xem mục Sửa và xóa theo trạng thái.

#### Câu hỏi khảo sát: Hệ thống có cho phép xóa câu hỏi khi đang có phiên làm việc trực tiếp không?
Cách hỏi khác: Có xóa được câu hỏi khi đang chạy không?; Xóa câu hỏi khi có live sessions?
Hệ thống không cho phép xóa hoặc sửa dữ liệu khi thực hiện các thao tác liên quan đến loại câu hỏi cho các trang cụ thể. Khi thực hiện, hệ thống hiển thị thông báo: "Question type should be empty for these pages: %s". Ngoài ra, hệ thống báo lỗi "You cannot delete questions from surveys %s while live sessions are in progress" nếu cố tình thực hiện. Xem mục Sửa và xóa theo trạng thái và Quy tắc chặn.

#### Câu hỏi khảo sát: Nút Lưu lựa chọn hiển thị trong điều kiện nào?
Cách hỏi khác: Khi nào nút Lưu lựa chọn mới hiện ra?; Điều kiện để thấy nút Lưu lựa chọn?
Nút Lưu lựa chọn chỉ hiển thị khi Loại câu hỏi khác với Ma trận hoặc Cách tính điểm là không tính điểm. Xem mục Quy trình và Hướng dẫn thao tác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Surveys ‣ Questions & Answers ‣ Questions.

Các danh mục cần khai báo trước:
*   Khảo sát
*   Trang
*   Mô hình
*   Chỉ số

Cách cấp số chứng từ: không có.

## Quy trình

Câu hỏi khảo sát không có trường trạng thái.

### Quy trình
Các bước chính của chức năng:
1. Chọn loại câu hỏi.
2. Nhấn nút Lưu lựa chọn để lưu thông tin.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - |

> **Lưu ý:** Nút **Lưu lựa chọn** chỉ hiển thị khi Loại câu hỏi khác với Ma trận hoặc Cách tính điểm là không tính điểm [Code].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới câu hỏi khảo sát

1. Truy cập menu Questions.
2. Chọn tạo mới câu hỏi khảo sát.
3. Nhập các thông tin bắt buộc:
    - Tiêu đề
    - Chế độ trang đánh giá
    - Lưới
4. Nhấn nút Lưu lựa chọn.

Kết quả: Hệ thống lưu thông tin câu hỏi khảo sát mới.

> **Lưu ý:** Nút Lưu lựa chọn chỉ hiển thị khi Loại câu hỏi khác Ma trận hoặc Cách tính điểm là no_scoring.

## Kịch bản minh họa

Người dùng thực hiện khảo sát với loại câu hỏi không thuộc nhóm Ma trận và có cách tính điểm là không tính điểm.

1. Người dùng chọn loại câu hỏi và thiết lập các thông tin cần thiết.
2. Người dùng nhấn nút Lưu lựa chọn.
3. Hệ thống thực thi hành động lưu lựa chọn.

Số liệu minh họa:
- Loại câu hỏi: Câu hỏi trắc nghiệm
- Cách tính điểm: Không tính điểm

Trạng thái và dữ liệu:
- Hệ thống tự điền: chưa xác định [?]
- Chứng từ được sinh: chưa xác định [?]
- Bút toán: chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (87 trường); 4 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tiêu đề | Title | Đặt tiêu đề cho câu hỏi. | Chuẩn bị ghi đè |
| Mô tả | Description | Mô tả chi tiết nội dung câu hỏi. | Chuẩn Odoo |
| Trình giữ chỗ | Placeholder | Hiển thị gợi ý khi người dùng chưa nhập câu trả lời. | Chuẩn Odoo |
| Hình nền | Background Image | Thiết lập hình ảnh nền cho câu hỏi. | Chuẩn Odoo |
| Khảo sát | Survey | Liên kết câu hỏi với khảo sát hoặc chứng nhận. | Chuẩn Odoo |
| Cách tính điểm | Scoring Type | Chọn cách tính điểm cho câu hỏi. | Chuẩn Odoo |
| Trình tự | Sequence | Xác định thứ tự hiển thị của câu hỏi. | Chuẩn Odoo |
| Is a page? | Is a page? | Xác định câu hỏi này có phải là một trang riêng biệt không. | Chuẩn Odoo |
| Lựa chọn câu hỏi | Questions Selection | Chọn cách thức chọn câu hỏi. | Chuẩn Odoo |
| # Câu hỏi được chọn ngẫu nhiên | # Questions Randomly Picked | Số lượng câu hỏi được chọn ngẫu nhiên. | Chuẩn Odoo |
| Trang | Page | Liên kết câu hỏi với trang khảo sát. | Chuẩn Odoo |
| Loại câu hỏi | Question Type | Chọn loại câu hỏi. | Chuẩn bị ghi đè |
| Scored | Scored | Xác định câu hỏi có tính điểm hay không. | Chuẩn Odoo |
| Correct numerical answer | Correct numerical answer | Nhập đáp án đúng dạng số. | Chuẩn Odoo |
| Correct date answer | Correct date answer | Nhập đáp án đúng là ngày. | Chuẩn Odoo |
| Correct datetime answer | Correct datetime answer | Nhập đáp án đúng là ngày giờ. | Chuẩn Odoo |
| Điểm | Score | Gán điểm cho đáp án đúng. | Chuẩn Odoo |
| Save as user email | Save as user email | Lưu câu trả lời của người dùng làm địa chỉ email. | Chuẩn Odoo |
| Save as user nickname | Save as user nickname | Lưu câu trả lời của người dùng làm biệt danh. | Chuẩn Odoo |
| Kiểu câu trả lời | Types of answers | Cấu hình các lựa chọn trả lời cho câu hỏi. | Chuẩn Odoo |
| Kiểu Ma trận | Matrix Type | Chọn kiểu ma trận cho câu hỏi. | Chuẩn bị ghi đè |
| Các hàng của ma trận | Matrix Rows | Cấu hình các hàng của ma trận. | Chuẩn bị ghi đè |
| The question is limited in time | The question is limited in time | Xác định câu hỏi có giới hạn thời gian hay không. | Chuẩn Odoo |
| Time limit (seconds) | Time limit (seconds) | Số giây giới hạn để trả lời câu hỏi. | Chuẩn Odoo |
| Hiển thị trường bình luận | Show Comments Field | - | Chuẩn Odoo |
| Lời bình | Comment Message | Nội dung lời bình cho câu hỏi. | Chuẩn Odoo |
| Bình luận là một câu trả lời | Comment is an answer | Tính bình luận là một câu trả lời. | Chuẩn Odoo |
| Xác nhận | Validate entry | Xác định câu hỏi có yêu cầu xác nhận hay không. | Chuẩn Odoo |
| Dữ liệu phải là một email hợp lệ | Input must be an email | Xác nhận dữ liệu nhập vào là email hợp lệ. | Chuẩn Odoo |
| Độ dài văn bản tối thiểu | Minimum Text Length | Giới hạn độ dài văn bản tối thiểu. | Chuẩn Odoo |
| Độ dài văn bản tối đa | Maximum Text Length | Giới hạn độ dài văn bản tối đa. | Chuẩn Odoo |
| Giá trị tối thiểu | Minimum value | Giới hạn giá trị số tối thiểu. | Chuẩn Odoo |
| Giá trị tối đa | Maximum value | Giới hạn giá trị số tối đa. | Chuẩn Odoo |
| Ngày nhỏ nhất | Minimum Date | Giới hạn ngày nhỏ nhất. | Chuẩn Odoo |
| Ngày lớn nhất | Maximum Date | Giới hạn ngày lớn nhất. | Chuẩn Odoo |
| Minimum Datetime | Minimum Datetime | Giới hạn ngày giờ nhỏ nhất. | Chuẩn Odoo |
| Maximum Datetime | Maximum Datetime | Giới hạn ngày giờ lớn nhất. | Chuẩn Odoo |
| Lỗi xác nhận | Validation Error | Thông báo lỗi khi xác nhận thất bại. | Chuẩn Odoo |
| Câu trả lời bắt buộc | Mandatory Answer | Xác định câu trả lời là bắt buộc. | Chuẩn Odoo |
| Thông báo lỗi | Error message | Thông báo lỗi khi câu trả lời bắt buộc bị bỏ trống. | Chuẩn Odoo |
| Câu hỏi kích hoạt được phép | Allowed Triggering Questions | Chọn các câu hỏi được phép kích hoạt. | Chuẩn Odoo |
| Bị đặt nhầm chỗ? | Is misplaced? | Xác định câu hỏi có đặt trước câu hỏi kích hoạt không. | Chuẩn Odoo |
| Câu trả lời kích hoạt | Triggering Answers | Chọn các câu trả lời kích hoạt câu hỏi này. | Chuẩn Odoo |
| Trọng số | Score Weight | Thiết lập trọng số cho câu hỏi. | Tùy chỉnh Xboss |
| Phương pháp chấm điểm ma trận | Matrix Scoring Method | The method used to calculate the score of the matrix question. | Tùy chỉnh Xboss |
| Các hàng và các phần của ma trận | Matrix Sections and Rows | Chọn các hàng và phần của ma trận. | Tùy chỉnh Xboss |
| Phần của ma trận | Matrix Section Ids | Chọn các phần của ma trận. | Tùy chỉnh Xboss |
| Nhãn cho các câu hỏi của ma trận | Matrix Question Label | Nhập nhãn cho câu hỏi ma trận. | Tùy chỉnh Xboss |
| Nhãn cho các tùy chọn của ma trận | Matrix Choices Label | Nhập nhãn cho các tùy chọn ma trận. | Tùy chỉnh Xboss |
| Đánh giá hiệu suất | Is Pa | - | Tùy chỉnh Xboss |
| Chế độ trang đánh giá | Appraisal Page Mode | Chọn chế độ trang đánh giá. | Tùy chỉnh Xboss |
| Thời gian tối thiểu | Minimum Time | - | Tùy chỉnh Xboss |
| Thời gian tối đa | Maximum Time | - | Tùy chỉnh Xboss |
| Bước giờ | Time Step | - | Tùy chỉnh Xboss |
| Khoảng tối thiểu | Minimum Range | - | Tùy chỉnh Xboss |
| Khoảng tối đa | Maximum Range | - | Tùy chỉnh Xboss |
| Bước phạm vi | Range Step | - | Tùy chỉnh Xboss |
| Tuần tối thiểu | Minimum Week | - | Tùy chỉnh Xboss |
| Tuần tối đa | Maximum Week | - | Tùy chỉnh Xboss |
| Bước tuần | Week Step | - | Tùy chỉnh Xboss |
| Tháng tối thiểu | Minimum Month | - | Tùy chỉnh Xboss |
| Tháng tối đa | Maximum Month | - | Tùy chỉnh Xboss |
| Bước tháng | Month Step | - | Tùy chỉnh Xboss |
| Độ dài mật khẩu tối thiểu | Password Minimum Length | - | Tùy chỉnh Xboss |
| Độ dài mật khẩu tối đa | Password Maximum Length | - | Tùy chỉnh Xboss |
| Ô nhập phải theo định dạng quy định | Input must be in specified pattern | - | Tùy chỉnh Xboss |
| Định dạng ô nhập văn bản | Textbox Pattern | - | Tùy chỉnh Xboss |
| Gợi ý của ô văn bản | Textbox Placeholder | - | Tùy chỉnh Xboss |
| Mô hình | Model | - | Tùy chỉnh Xboss |
| Mô hình | Model | - | Tùy chỉnh Xboss |
| Hiển thị trường đường sá? | Show Street Field? | - | Tùy chỉnh Xboss |
| Hiển thị trường đường sá 2 | Show Street2 Field? | - | Tùy chỉnh Xboss |
| Hiển thị trường mã bưu chính? | Show Zip Field? | - | Tùy chỉnh Xboss |
| Hiện thị trường thành phố? | Show City Field? | - | Tùy chỉnh Xboss |
| Hiển thị trường bang/tỉnh? | Show State Field? | - | Tùy chỉnh Xboss |
| Hiển thị trường quốc gia? | Show Country Field? | - | Tùy chỉnh Xboss |
| Nhãn đường sá | Street Label | - | Tùy chỉnh Xboss |
| Nhãn đường xá 2 | Street 2 Label | - | Tùy chỉnh Xboss |
| Nhãn mã bưu chính | Zip Label | - | Tùy chỉnh Xboss |
| Nhãn thành phố | City Label | - | Tùy chỉnh Xboss |
| Nhãn quốc gia | Country Label | Hiển thị nhãn quốc gia. | Tùy chỉnh Xboss |
| Nhãn Bang/Tỉnh | State Label | Hiển thị nhãn Bang/Tỉnh. | Tùy chỉnh Xboss |
| Lưới | Grid | Chọn loại lưới hiển thị. | Tùy chỉnh Xboss |
| Chỉ số | Indicator | Chọn chỉ số cần theo dõi. | Tùy chỉnh Xboss |
| Giá trị mục tiêu | Target Value | Nhập giá trị mục tiêu. | Tùy chỉnh Xboss |
| Giá trị tối đa | Max Value | Maximum value of the indicator | Tùy chỉnh Xboss |
| Hiển thị mô tả hành vi | Skill Description Help Display Mode | Chọn cách hiển thị mô tả hành vi. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tiêu đề | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Trình giữ chỗ | Tự tính | tự tính từ Loại câu hỏi (có lưu) | - | Luôn sửa được |
| Hình nền | Tự tính | tự tính từ Is a page? (có lưu) | - | Luôn sửa được |
| Khảo sát | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Cách tính điểm | Tự lấy | lấy từ Khảo sát | - | Không sửa tay (tự tính hoặc tự lấy) |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Is a page? | Người dùng nhập | - | - | Luôn sửa được |
| Lựa chọn câu hỏi | Tự lấy | lấy từ Khảo sát | - | Không sửa tay (tự tính hoặc tự lấy) |
| # Câu hỏi được chọn ngẫu nhiên | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Trang | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Loại câu hỏi | Tự tính | tự tính từ Is a page? (có lưu) | Khi không Is a page? | Luôn sửa được |
| Scored | Tự tính | tự tính từ Loại câu hỏi, Cách tính điểm, Correct date answer, Correct datetime answer (có lưu) | - | Luôn sửa được |
| Correct numerical answer | Người dùng nhập | - | Khi Scored và Loại câu hỏi là Giá trị kiểu số | Luôn sửa được |
| Correct date answer | Người dùng nhập | - | Khi Scored và Loại câu hỏi là Ngày | Luôn sửa được |
| Correct datetime answer | Người dùng nhập | - | Khi Scored và Loại câu hỏi là Datetime | Luôn sửa được |
| Điểm | Người dùng nhập | - | - | Luôn sửa được |
| Save as user email | Tự tính | tự tính từ Loại câu hỏi, Dữ liệu phải là một email hợp lệ (có lưu) | - | Luôn sửa được |
| Save as user nickname | Tự tính | tự tính từ Loại câu hỏi (có lưu) | - | Luôn sửa được |
| Kiểu câu trả lời | Người dùng nhập | - | - | Luôn sửa được |
| Kiểu Ma trận | Người dùng nhập | mặc định Một lựa chọn mỗi hàng | Khi Loại câu hỏi là Ma trận | Luôn sửa được |
| Các hàng của ma trận | Tự tính | tự tính từ Các hàng và các phần của ma trận | - | Luôn sửa được |
| The question is limited in time | Người dùng nhập | - | - | Luôn sửa được |
| Time limit (seconds) | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị trường bình luận | Người dùng nhập | - | - | Luôn sửa được |
| Lời bình | Người dùng nhập | - | - | Luôn sửa được |
| Bình luận là một câu trả lời | Người dùng nhập | - | - | Luôn sửa được |
| Xác nhận | Tự tính | tự tính từ Loại câu hỏi (có lưu) | - | Luôn sửa được |
| Dữ liệu phải là một email hợp lệ | Người dùng nhập | điền khi đổi Loại câu hỏi, Xác nhận | - | Luôn sửa được |
| Độ dài văn bản tối thiểu | Người dùng nhập | mặc định 0; điền khi đổi Loại câu hỏi, Xác nhận | Khi Xác nhận và Loại câu hỏi là Hộp văn bản 1 dòng | Luôn sửa được |
| Độ dài văn bản tối đa | Người dùng nhập | mặc định 0; điền khi đổi Loại câu hỏi, Xác nhận | Khi Xác nhận và Loại câu hỏi là Hộp văn bản 1 dòng | Luôn sửa được |
| Giá trị tối thiểu | Người dùng nhập | mặc định 0.0; điền khi đổi Loại câu hỏi, Xác nhận | Khi Xác nhận và Loại câu hỏi là Giá trị kiểu số | Luôn sửa được |
| Giá trị tối đa | Người dùng nhập | mặc định 0.0; điền khi đổi Loại câu hỏi, Xác nhận | Khi Xác nhận và Loại câu hỏi là Giá trị kiểu số | Luôn sửa được |
| Ngày nhỏ nhất | Người dùng nhập | điền khi đổi Loại câu hỏi, Xác nhận | Khi Xác nhận và Loại câu hỏi là Ngày và không Ngày lớn nhất | Luôn sửa được |
| Ngày lớn nhất | Người dùng nhập | điền khi đổi Loại câu hỏi, Xác nhận | Khi Xác nhận và Loại câu hỏi là Ngày và không Ngày nhỏ nhất | Luôn sửa được |
| Minimum Datetime | Người dùng nhập | điền khi đổi Loại câu hỏi, Xác nhận | Khi Xác nhận và Loại câu hỏi là Datetime và không Maximum Datetime | Luôn sửa được |
| Maximum Datetime | Người dùng nhập | điền khi đổi Loại câu hỏi, Xác nhận | Khi Xác nhận và Loại câu hỏi là Datetime và không Minimum Datetime | Luôn sửa được |
| Lỗi xác nhận | Người dùng nhập | - | - | Luôn sửa được |
| Câu trả lời bắt buộc | Người dùng nhập | - | - | Luôn sửa được |
| Thông báo lỗi | Người dùng nhập | - | - | Luôn sửa được |
| Câu hỏi kích hoạt được phép | Tự tính | tự tính từ Khảo sát, Câu trả lời kích hoạt | - | Luôn sửa được |
| Bị đặt nhầm chỗ? | Tự tính | tự tính từ Khảo sát, Câu trả lời kích hoạt | - | Luôn sửa được |
| Câu trả lời kích hoạt | Người dùng nhập | - | - | Luôn sửa được |
| Trọng số | Người dùng nhập | mặc định 1.0 | - | Luôn sửa được |
| Phương pháp chấm điểm ma trận | Người dùng nhập | mặc định Tính tổng | - | Luôn sửa được |
| Các hàng và các phần của ma trận | Người dùng nhập | - | - | Luôn sửa được |
| Phần của ma trận | Tự tính | tự tính từ Các hàng và các phần của ma trận | - | Luôn sửa được |
| Nhãn cho các câu hỏi của ma trận | Người dùng nhập | - | - | Luôn sửa được |
| Nhãn cho các tùy chọn của ma trận | Người dùng nhập | - | - | Luôn sửa được |
| Đánh giá hiệu suất | Tự lấy | lấy từ Khảo sát | - | Luôn sửa được |
| Chế độ trang đánh giá | Người dùng nhập | mặc định Mặc định | Luôn bắt buộc | Luôn sửa được |
| Thời gian tối thiểu | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_time | Luôn sửa được |
| Thời gian tối đa | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_time | Luôn sửa được |
| Bước giờ | Người dùng nhập | mặc định 60 | - | Luôn sửa được |
| Khoảng tối thiểu | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_range | Luôn sửa được |
| Khoảng tối đa | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_range | Luôn sửa được |
| Bước phạm vi | Người dùng nhập | - | - | Luôn sửa được |
| Tuần tối thiểu | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_week | Luôn sửa được |
| Tuần tối đa | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_week | Luôn sửa được |
| Bước tuần | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Tháng tối thiểu | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_month | Luôn sửa được |
| Tháng tối đa | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_month | Luôn sửa được |
| Bước tháng | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Độ dài mật khẩu tối thiểu | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_password | Luôn sửa được |
| Độ dài mật khẩu tối đa | Người dùng nhập | - | Khi Xác nhận và Loại câu hỏi là que_sh_password | Luôn sửa được |
| Ô nhập phải theo định dạng quy định | Người dùng nhập | - | - | Luôn sửa được |
| Định dạng ô nhập văn bản | Người dùng nhập | - | Khi Ô nhập phải theo định dạng quy định là đúng | Luôn sửa được |
| Gợi ý của ô văn bản | Người dùng nhập | - | - | Luôn sửa được |
| Mô hình | Người dùng nhập | - | - | Luôn sửa được |
| Mô hình | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị trường đường sá? | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị trường đường sá 2 | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị trường mã bưu chính? | Người dùng nhập | - | - | Luôn sửa được |
| Hiện thị trường thành phố? | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị trường bang/tỉnh? | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị trường quốc gia? | Người dùng nhập | - | - | Luôn sửa được |
| Nhãn đường sá | Người dùng nhập | - | Khi Hiển thị trường đường sá? là đúng | Luôn sửa được |
| Nhãn đường xá 2 | Người dùng nhập | - | Khi Hiển thị trường đường sá 2 là đúng | Luôn sửa được |
| Nhãn mã bưu chính | Người dùng nhập | - | Khi Hiển thị trường mã bưu chính? là đúng | Luôn sửa được |
| Nhãn thành phố | Người dùng nhập | - | Khi Hiện thị trường thành phố? là đúng | Luôn sửa được |
| Nhãn quốc gia | Người dùng nhập | - | Khi Hiển thị trường quốc gia? là đúng | Luôn sửa được |
| Nhãn Bang/Tỉnh | Người dùng nhập | - | Khi Hiển thị trường bang/tỉnh? là đúng | Luôn sửa được |
| Lưới | Người dùng nhập | mặc định 12 | Luôn bắt buộc | Luôn sửa được |
| Chỉ số | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị mục tiêu | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị tối đa | Người dùng nhập | mặc định 120 | - | Luôn sửa được |
| Hiển thị mô tả hành vi | Người dùng nhập | mặc định Mặc định | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại câu hỏi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Câu hỏi lựa chọn: một câu trả lời duy nhất | - |
| Câu hỏi lựa chọn: cho phép nhiều câu trả lời | - |
| Hộp văn bản nhiều dòng | - |
| Hộp văn bản 1 dòng | - |
| Giá trị kiểu số | - |
| Ngày | - |
| Datetime | - |
| Ma trận | - |
| QR Code | - |
| Mã vạch | - |
| Địa điểm | - |

Giá trị của Kiểu Ma trận:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Một lựa chọn mỗi hàng | - |
| Nhiều lựa chọn cho mỗi hàng | - |
| Ma trận tùy chỉnh | - |

Giá trị của Phương pháp chấm điểm ma trận:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tính tổng | - |
| Tính trung bình | - |

Giá trị của Chế độ trang đánh giá:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mặc định | - |
| Đánh giá KPI | - |
| Đánh giá năng lực chuyên môn | - |
| Đánh giá năng lực chung | - |
| Kết quả đánh giá | - |
| Định hướng nghề nghiệp | - |

Giá trị của Lưới:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| 1 | - |
| 2 | - |
| 3 | - |
| 4 | - |
| 5 | - |
| 6 | - |
| 7 | - |
| 8 | - |
| 9 | - |
| 10 | - |
| 11 | - |
| 12 | - |

Giá trị của Hiển thị mô tả hành vi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mặc định | - |
| Kết hợp | - |
| Nâng cao | - |
| Tổng hợp | - |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- # Câu hỏi được chọn ngẫu nhiên: mặc định 1
- Kiểu Ma trận: mặc định Một lựa chọn mỗi hàng
- Độ dài văn bản tối thiểu: mặc định 0; điền khi đổi Loại câu hỏi, Xác nhận
- Độ dài văn bản tối đa: mặc định 0; điền khi đổi Loại câu hỏi, Xác nhận
- Giá trị tối thiểu: mặc định 0.0; điền khi đổi Loại câu hỏi, Xác nhận
- Giá trị tối đa: mặc định 0.0; điền khi đổi Loại câu hỏi, Xác nhận
- Trọng số: mặc định 1.0
- Phương pháp chấm điểm ma trận: mặc định Tính tổng
- Chế độ trang đánh giá: mặc định Mặc định
- Bước giờ: mặc định 60
- Bước tuần: mặc định 1
- Bước tháng: mặc định 1
- Lưới: mặc định 12
- Giá trị tối đa: mặc định 120
- Hiển thị mô tả hành vi: mặc định Mặc định

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại câu hỏi, Xác nhận: hệ thống điền Độ dài văn bản tối thiểu, Độ dài văn bản tối đa, Giá trị tối thiểu, Giá trị tối đa, Dữ liệu phải là một email hợp lệ, Ngày lớn nhất, Maximum Datetime, Ngày nhỏ nhất, Minimum Datetime

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Trình giữ chỗ, Hình nền, Trang, Loại câu hỏi, Scored, Save as user email, Save as user nickname, Xác nhận

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| save_choices | ẩn khi Loại câu hỏi khác Ma trận hoặc Cách tính điểm là no_scoring | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Lưu lựa chọn trên Câu hỏi khảo sát
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực thi hành động lưu lựa chọn.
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
| Lưu thay đổi Is a page? | "Question type should be empty for these pages: %s" | [?] |
| Lưu | "You cannot delete questions from surveys "%(survey_names)s" while live sessions are in progress." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A length must be positive!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Max length cannot be smaller than min length!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Max value cannot be smaller than min value!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Max date cannot be smaller than min date!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Max datetime cannot be smaller than min datetime!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "An answer score for a non-multiple choice question cannot be negative!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "All "Is a scored question = True" and "Question Type: Datetime" questions need an answer" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "All "Is a scored question = True" and "Question Type: Date" questions need an answer" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Khảo sát | Khóa khi luôn khóa trên một số màn hình | Không |
| Cách tính điểm | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Lựa chọn câu hỏi | Không sửa tay (tự tính hoặc tự lấy) | Không |

Thêm và xóa dữ liệu
Hệ thống không cho phép xóa hoặc sửa dữ liệu khi thực hiện các thao tác liên quan đến loại câu hỏi cho các trang cụ thể. Khi thực hiện, hệ thống hiển thị thông báo: "Question type should be empty for these pages: %s".

Xóa chứng từ
Chưa xác định [?].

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
| survey user | có | có | có | có |
| survey manager | có | có | có | có |
| hr appraisal manager | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng; quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.
Đối với đa công ty, hệ thống kiểm tra trường công ty và áp dụng quy tắc lọc theo công ty để đảm bảo dữ liệu riêng biệt. Các trường, nút và menu sẽ bị ẩn dựa trên nhóm quyền của người dùng.
Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để thực hiện hành động vượt phân quyền khi cần thiết.
Nhóm Quản trị viên khảo sát có quyền xem, tạo, sửa và xóa toàn bộ câu hỏi khảo sát.
Nhóm Người dùng khảo sát có quyền xem toàn bộ câu hỏi nhưng chỉ được tạo, sửa và xóa các câu hỏi liên kết với khảo sát do chính họ tạo.
Nhóm Quản trị viên đánh giá có quyền xem, tạo, sửa và xóa các câu hỏi thuộc loại đánh giá.
Người dùng cơ bản có quyền xem các câu hỏi thuộc loại đánh giá.
Các quyền khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Câu hỏi | Danh sách dòng con của chứng từ | Câu hỏi khảo sát |
| Kiểu câu trả lời | Danh sách dòng con của chứng từ | Nhãn khảo sát |
| Các hàng của ma trận | Danh sách dòng con của chứng từ | Nhãn khảo sát |
| Câu trả lời | Danh sách dòng con của chứng từ | - |
| Các hàng và các phần của ma trận | Danh sách dòng con của chứng từ | Nhãn khảo sát |
| Phần của ma trận | Danh sách dòng con của chứng từ | Nhãn khảo sát |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-056 | Trường Câu hỏi ma trận (Matrix Question Label) và các trường liên quan đến cấu trúc ma trận không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị không ảnh hưởng đến tính toán nội bộ của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/survey_question.md#trường) | Giữ nguyên vì trường này phục vụ việc tính toán và không cần hiển thị trực tiếp trên giao diện. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/survey_question.md](../../_tech/nhan_su_luong/survey_question.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
