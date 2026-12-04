---
title: Cuộc thi nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.contest
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Cuộc thi nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cuộc thi nhân viên là chức năng cho phép tạo và quản lý các cuộc thi trong công ty.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Người dùng cơ bản, Người dùng thi tuyển, và Quản trị viên thi tuyển.
- [Quy trình](#quy-trình): Mới -> Đã xác nhận -> Đang diễn ra -> Kết thúc hoặc Hủy.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Start, Done, Cancel, Reset to New, Xem danh sách đơn đăng ký, Xem danh sách người thắng cuộc.
- [Chặn chính](#quy-tắc-chặn): Không cho phép thay đổi Phương thức bình chọn sau khi đã có lượt bình chọn.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Cuộc thi nhân viên: Làm thế nào để hủy một cuộc thi?
Cách hỏi khác: Cách hủy cuộc thi?; Làm sao để đưa cuộc thi về trạng thái Hủy?
Nhấn nút Cancel. Hệ thống sẽ cập nhật trạng thái thành Hủy. Xem mục Hủy.

#### Cuộc thi nhân viên: Làm thế nào để đặt lại cuộc thi về trạng thái Mới?
Cách hỏi khác: Cách reset cuộc thi?; Làm sao để đưa cuộc thi về trạng thái Mới?
Nhấn nút Reset to New. Hệ thống sẽ cập nhật trạng thái về Mới. Xem mục Đặt lại mới.

#### Cuộc thi nhân viên: Tại sao không xem được danh sách đơn đăng ký khi cuộc thi vẫn đang mở?
Cách hỏi khác: Tại sao hệ thống báo "The contest is still open for submissions"?
Hệ thống chỉ cho phép xem danh sách đơn đăng ký khi thời điểm kết thúc nộp đơn đã qua. Nếu thời điểm kết thúc nộp đơn lớn hơn hoặc bằng thời điểm hiện tại, hệ thống sẽ hiển thị thông báo lỗi. Xem mục Nút bấm và chức năng.

#### Cuộc thi nhân viên: Tại sao không thể thay đổi loại bình chọn sau khi đã có lượt bình chọn?
Cách hỏi khác: Tại sao hệ thống báo lỗi khi đổi loại bình chọn?; Làm sao để đổi loại bình chọn khi đã có người tham gia?
Hệ thống ngăn chặn việc thay đổi loại bình chọn nếu đã có dữ liệu bình chọn. Khi thực hiện các hành động như nhấn nút Start, Done, Confirm, Cancel hoặc Lưu thay đổi, nếu phát hiện vi phạm, hệ thống sẽ báo lỗi "You cannot change the vote type after votes have been cast." Xem mục Nút bấm và chức năng.

#### Cuộc thi nhân viên: Làm thế nào để xác nhận một cuộc thi mới?
Cách hỏi khác: Cách xác nhận cuộc thi?; Làm sao để chuyển sang trạng thái Đã xác nhận?
Nhấn nút Confirm. Hệ thống sẽ cập nhật trạng thái thành Đã xác nhận, cập nhật Chuỗi và cập nhật công ty cho chuỗi nếu có. Xem mục Xác nhận.

#### Cuộc thi nhân viên: Làm thế nào để kết thúc một cuộc thi?
Cách hỏi khác: Cách hoàn thành cuộc thi?; Làm sao để chuyển trạng thái sang Kết thúc?
Nhấn nút Done và xác nhận thông báo hệ thống. Hệ thống sẽ cập nhật trạng thái thành Kết thúc. Xem mục Kết thúc.

#### Cuộc thi nhân viên: Trường Công ty có thể chỉnh sửa thủ công không?
Cách hỏi khác: Có thể sửa trường Công ty không?; chỉnh sửa thông tin công ty.
Trường Công ty không cho phép chỉnh sửa thủ công. Xem mục Sửa và xóa theo trạng thái.

#### Cuộc thi nhân viên: Hệ thống tự động lấy dữ liệu gì khi tạo mới?
Cách hỏi khác: Khi tạo mới hệ thống lấy gì?; dữ liệu tự động khi tạo mới.
Hệ thống tự động lấy ID chuỗi từ chuỗi số được tạo mới dựa trên mã chuỗi và công ty của Cuộc thi nhân viên. Xem mục Nút bấm và chức năng.

#### Cuộc thi nhân viên: Các trường nào bị khóa khi trạng thái không phải là Mới?
Cách hỏi khác: Khi trạng thái khác Mới thì sửa được gì?; khóa trường nào khi không ở trạng thái Mới.
Các trường Tên, Danh mục, Người phụ trách, Mô tả ngắn, Giới thiệu, Ngày bắt đầu, Bắt đầu nộp bài, Phòng ban, Mẫu Email, Mã chuỗi, Múi giờ, Số bài dự thi tối đa, Số ảnh tối thiểu, Số ảnh tối đa, Dung lượng ảnh tối đa, Có bình chọn, Phương thức bình chọn, Bình chọn riêng tư, Loại bình chọn, Cho phép bình luận các bài dự thi và Bắt đầu bình chọn bị khóa khi Trạng thái khác Mới. Xem mục Sửa và xóa theo trạng thái.

#### Cuộc thi nhân viên: Nút Reset to New có tác động gì đến hệ thống?
Cách hỏi khác: Reset to New làm gì?; chức năng nút Reset to New.
Hệ thống cập nhật trạng thái về Mới, kiểm tra thay đổi loại bình chọn khi đã có bình chọn, cập nhật mã chuỗi và tạo hoặc cập nhật chuỗi số định danh cho Cuộc thi nhân viên, đồng thời cập nhật công ty nếu có thay đổi. Xem mục Nút bấm và chức năng.

#### Cuộc thi nhân viên: Hệ thống báo lỗi gì khi xem danh sách đơn đăng ký quá sớm?
Cách hỏi khác: Tại sao không xem được đơn đăng ký; báo lỗi gì khi xem danh sách đơn.
Hệ thống báo "The contest is still open for submissions. You can view the entries after the submission deadline." nếu thời điểm kết thúc nộp đơn lớn hơn hoặc bằng thời điểm hiện tại. Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Truy cập menu Contest ‣ Contest để thực hiện cấu hình.

Các danh mục cần khai báo trước gồm:
*   Danh mục
*   Người phụ trách
*   Mẫu Email
*   Công ty
*   Chuỗi

Các trường bắt buộc phải nhập khi tạo mới:
*   Tên
*   Danh mục
*   Giới thiệu
*   Ngày bắt đầu
*   Ngày kết thúc
*   Bắt đầu nộp bài
*   Kết thúc nộp bài
*   Mã chuỗi
*   Múi giờ

Không có thông tin về tham số cần bật và cách cấp số chứng từ.

## Quy trình

Mới -> Đã xác nhận -> Đang diễn ra -> Kết thúc / Hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Mới | Đã xác nhận | Confirm | - | Chưa xác định [?] |
| Đã xác nhận | Đang diễn ra | Start | Contest Organizer | Chưa xác định [?] |
| Đang diễn ra | Kết thúc | Done | Contest Organizer | Chưa xác định [?] |
| Mới, Đã xác nhận, Kết thúc | Hủy | Cancel | Contest Organizer | Chưa xác định [?] |
| Hủy | Mới | Reset to New | Administrator | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn Tên
2. Chọn Danh mục
3. Nhập Giới thiệu
4. Chọn Ngày bắt đầu
5. Chọn Ngày kết thúc
6. Chọn Bắt đầu nộp bài
7. Chọn Kết thúc nộp bài
8. Nhập Mã chuỗi
9. Chọn Múi giờ
10. Nhấn nút lưu để tạo mới.
Kết quả: Hệ thống tạo mới Cuộc thi nhân viên với trạng thái Mới.

### Xác nhận
1. Nhấn nút Confirm.
Kết quả: Hệ thống chuyển trạng thái Cuộc thi nhân viên sang Đã xác nhận.

### Bắt đầu
1. Nhấn nút Start.
Kết quả: Hệ thống chuyển trạng thái Cuộc thi nhân viên sang Đang diễn ra.

### Kết thúc
1. Nhấn nút Done.
2. Xác nhận thông báo hệ thống.
Kết quả: Hệ thống chuyển trạng thái Cuộc thi nhân viên sang Kết thúc.

### Hủy
1. Nhấn nút Cancel.
Kết quả: Hệ thống chuyển trạng thái Cuộc thi nhân viên sang Hủy.

### Đặt lại mới
1. Nhấn nút Reset to New.
Kết quả: Hệ thống chuyển trạng thái Cuộc thi nhân viên về Mới.

### Xem danh sách tham gia
1. Nhấn nút Xem danh sách tham gia.
Kết quả: Hệ thống hiển thị danh sách tham gia.

### Xem danh sách người thắng cuộc
1. Nhấn nút Xem danh sách người thắng cuộc.
Kết quả: Hệ thống hiển thị danh sách người thắng cuộc.

> **Lưu ý:** Các nút **Start**, **Done**, **Cancel**, **Reset to New** và **Xem danh sách tham gia** yêu cầu quyền của người dùng thuộc nhóm **Contest Organizer**. Nút **Reset to New** yêu cầu quyền của **Administrator**.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo và bắt đầu Cuộc thi nhân viên

Kịch bản này mô tả quy trình từ khi khởi tạo đến khi bắt đầu diễn ra của một Cuộc thi nhân viên.

1. Người dùng tạo Cuộc thi nhân viên với trạng thái Mới.
2. Người dùng nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
3. Người dùng nhấn nút Start để chuyển trạng trị sang Đang diễn ra.
   - Hệ thống kiểm tra nếu có loại bình chọn và loại bình chọn mới khác với loại bình chọn hiện tại thì báo lỗi "You cannot change the vote type after votes have been cast." [Code]
   - Hệ thống cập nhật trạng thái thành Đang diễn ra [Code].
   - Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.
4. Hệ thống tự động cập nhật trạng thái thành Đang diễn ra khi thực hiện hành động Start.

> **Lưu ý:** Hệ thống không sinh chứng từ mới trong quá trình chuyển đổi trạng thái này.

Số liệu minh họa:
- Trạng thái ban đầu: Mới
- Trạng thái sau khi nhấn Confirm: Đã xác nhận
- Trạng thái sau khi nhấn Start: Đang diễn ra
- Bút toán: Nợ/Có theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (41 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên cuộc thi | Tùy chỉnh Xboss |
| Danh mục | Category | Danh mục cuộc thi nhân viên | Tùy chỉnh Xboss |
| Loại | Type | Loại hình thức cuộc thi | Tùy chỉnh Xboss |
| Người phụ trách | Responsible | Người phụ trách quản lý cuộc thi | Tùy chỉnh Xboss |
| Mô tả ngắn | Short Description | Mô tả ngắn gọn về cuộc thi | Tùy chỉnh Xboss |
| Giới thiệu | Intro | Nội dung giới thiệu và quy định cuộc thi | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Thời điểm bắt đầu cuộc thi | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | Thời điểm kết thúc cuộc thi | Tùy chỉnh Xboss |
| Bắt đầu nộp bài | Submission Start | Thời điểm bắt đầu nộp bài dự thi | Tùy chỉnh Xboss |
| Kết thúc nộp bài | Submission End | Thời điểm kết thúc nộp bài dự thi | Tùy chỉnh Xboss |
| Bật kiểm duyệt | Is Review Open | Cho phép nhân viên kiểm duyệt bài dự thi | Tùy chỉnh Xboss |
| Phòng ban | Departments | Danh sách phòng ban tham gia | Tùy chỉnh Xboss |
| Mẫu Email | Email Template | Mẫu email gửi khi có bài dự thi mới | Tùy chỉnh Xboss |
| Trạng thái | Status | Trạng thái hiện tại của cuộc thi | Tùy chỉnh Xboss |
| Công ty | Company | Công ty tổ chức cuộc thi | Tùy chỉnh Xboss |
| Hoạt động | Active | Trạng thái kích hoạt cuộc thi | Tùy chỉnh Xboss |
| Trạng thái người dùng | User Status | Trạng thái người dùng trong cuộc thi | Tùy chỉnh Xboss |
| Mã chuỗi | Sequence Code | Tiền tố mã số cho bài dự thi | Tùy chỉnh Xboss |
| Chuỗi | Sequence | Chuỗi tạo số thứ tự bài dự thi | Tùy chỉnh Xboss |
| Múi giờ | Timezone | Múi giờ áp dụng cho cuộc thi | Tùy chỉnh Xboss |
| Lý do | Reason | Lý do hủy bỏ cuộc thi | Tùy chỉnh Xboss |
| Số bài dự thi tối đa | Maximum Entries | Số lượng bài dự thi tối đa mỗi người | Tùy chỉnh Xboss |
| Có thể chỉnh sửa | Can Edit | Cho phép chỉnh sửa thông tin cuộc thi | Tùy chỉnh Xboss |
| Ẩn trên cổng thông tin | Hide in Portal | Ẩn thông tin trên cổng thông tin | Tùy chỉnh Xboss |
| Số ảnh tối thiểu | Minimum Photo | Số lượng ảnh tối thiểu yêu cầu | Tùy chỉnh Xboss |
| Số ảnh tối đa | Maximum Photo | Số lượng ảnh tối đa cho phép | Tùy chỉnh Xboss |
| Dung lượng ảnh tối đa | Maximum Photo Size | Dung lượng ảnh tối đa cho phép | Tùy chỉnh Xboss |
| Có bình chọn | Has Voting | Xác định có cho phép bình chọn hay không | Tùy chỉnh Xboss |
| Phương thức bình chọn | Vote Method | Phương thức thực hiện bình chọn | Tùy chỉnh Xboss |
| Bình chọn riêng tư | Private Votes | Danh sách bình chọn riêng tư | Tùy chỉnh Xboss |
| Loại bình chọn | Vote Type | Loại hình thức bình chọn | Tùy chỉnh Xboss |
| Bình chọn kèm bình luận | Vote With Comments | Cho phép bình luận khi bình chọn | Tùy chỉnh Xboss |
| Cho phép bình luận các bài dự thi | Allow Entry Discussion | Cho phép bình luận vào bài dự thi | Tùy chỉnh Xboss |
| Bắt đầu bình chọn | Vote Start | Thời điểm bắt đầu bình chọn | Tùy chỉnh Xboss |
| Kết thúc bình chọn | Vote End | Thời điểm kết thúc bình chọn | Tùy chỉnh Xboss |
| Có thể bình chọn | Can Vote | Cho phép quyền bình chọn | Tùy chỉnh Xboss |
| Tất cả bài dự thi | All Entries | Danh sách tất cả bài dự thi | Tùy chỉnh Xboss |
| Số lượng bài dự thi | Number of Entries | Tổng số lượng bài dự thi | Tùy chỉnh Xboss |
| Bài dự thi | Entries | Danh sách các bài dự thi | Tùy chỉnh Xboss |
| Người chiến thắng | Winners | Danh sách người chiến thắng | Tùy chỉnh Xboss |
| Số lượng người chiến thắng | Number of Winners | Số lượng người chiến thắng | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Danh mục | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Loại | Tự lấy | lấy từ Danh mục | - | Luôn sửa được |
| Người phụ trách | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Mô tả ngắn | Người dùng nhập | - | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Giới thiệu | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Ngày bắt đầu | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Ngày kết thúc | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Bắt đầu nộp bài | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Kết thúc nộp bài | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Bật kiểm duyệt | Tự tính | tự tính | - | Luôn sửa được |
| Phòng ban | Tự tính | điền khi đổi Danh mục | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Mẫu Email | Tự tính | điền khi đổi Danh mục | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Trạng thái | Người dùng nhập | mặc định Mới | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Danh mục | - | Không sửa tay (tự tính hoặc tự lấy) |
| Hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Trạng thái người dùng | Tự tính | tự tính từ Uid, Bài dự thi, Bắt đầu bình chọn, Kết thúc bình chọn | - | Luôn sửa được |
| Mã chuỗi | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Chuỗi | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Múi giờ | Tự tính | tự tính từ Danh mục (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Lý do | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Số bài dự thi tối đa | Người dùng nhập | điền khi đổi Danh mục | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Có thể chỉnh sửa | Tự tính | tự tính | - | Luôn sửa được |
| Ẩn trên cổng thông tin | Người dùng nhập | - | - | Khóa khi không Có thể chỉnh sửa |
| Số ảnh tối thiểu | Người dùng nhập | điền khi đổi Danh mục | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Số ảnh tối đa | Người dùng nhập | điền khi đổi Danh mục | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Dung lượng ảnh tối đa | Người dùng nhập | điền khi đổi Danh mục | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Có bình chọn | Người dùng nhập | điền khi đổi Danh mục | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Phương thức bình chọn | Người dùng nhập | điền khi đổi Danh mục | Khi Có bình chọn | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Bình chọn riêng tư | Người dùng nhập | điền khi đổi Danh mục | Khi Có bình chọn và Phương thức bình chọn là private | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Loại bình chọn | Người dùng nhập | điền khi đổi Danh mục | Khi Có bình chọn | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Bình chọn kèm bình luận | Người dùng nhập | điền khi đổi Danh mục | - | Luôn sửa được |
| Cho phép bình luận các bài dự thi | Người dùng nhập | điền khi đổi Danh mục | - | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Bắt đầu bình chọn | Người dùng nhập | - | Khi Có bình chọn | Khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa |
| Kết thúc bình chọn | Người dùng nhập | - | Khi Có bình chọn | Luôn sửa được |
| Có thể bình chọn | Tự tính | tự tính | - | Luôn sửa được |
| Tất cả bài dự thi | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng bài dự thi | Tự tính | tự tính từ Tất cả bài dự thi | - | Luôn sửa được |
| Bài dự thi | Người dùng nhập | - | - | Luôn sửa được |
| Người chiến thắng | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng người chiến thắng | Tự tính | tự tính từ Người chiến thắng | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mới | Chứng từ mới tạo |
| Đã xác nhận | Chứng từ đã được xác nhận |
| Đang diễn ra | Cuộc thi đang diễn ra |
| Kết thúc | Cuộc thi đã kết thúc |
| Hủy | Chứng từ bị hủy |

Giá trị của Trạng thái người dùng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mới | - |
| Đang đợi bình chọn | - |
| Đã bình chọn | - |

## Giá trị tự động điền

Lúc tạo mới:
- Người phụ trách: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Mới
- Hoạt động: mặc định True

Khi chọn hoặc đổi trường trên form:
- Khi đổi Danh mục: hệ thống điền Cho phép bình luận các bài dự thi, Phòng ban, Có bình chọn, Mẫu Email, Số bài dự thi tối đa, Số ảnh tối đa, Dung lượng ảnh tối đa, Số ảnh tối thiểu, Bình chọn riêng tư, Phương thức bình chọn, Loại bình chọn, Bình chọn kèm bình luận

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Chuỗi (gán thêm khi lưu mới), Múi giờ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | ẩn khi Trạng thái khác Mới | - | Tùy chỉnh Xboss | có |
| Start | ẩn khi Trạng thái khác Đã xác nhận | Contest Organizer | Tùy chỉnh Xboss | có |
| Done | ẩn khi Trạng thái khác Đang diễn ra | Contest Organizer | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái không thuộc (Đã xác nhận, Đang diễn ra) | Contest Organizer | Tùy chỉnh Xboss | có |
| Reset to New | ẩn khi Trạng thái khác Hủy | Administrator | Tùy chỉnh Xboss | có |
| action_view_entries | luôn hiện | Contest Organizer | Tùy chỉnh Xboss | có |
| %(hr_contest_winner_entry_action)d | ẩn khi Trạng thái không thuộc (Đang diễn ra, Kết thúc) | - | - | có |

- Kích hoạt: nút Xem danh sách đơn đăng ký trên Cuộc thi nhân viên
- Ai được chạy: Contest Organizer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Cuộc thi phải ở trạng thái Kết thúc. Thiếu thì hệ thống báo "The contest is still open for submissions. You can view the entries after the submission deadline."
- Các bước xử lý:
  1. Hệ thống kiểm tra thời điểm kết thúc nộp đơn của cuộc thi.
  2. Nếu thời điểm kết thúc nộp đơn lớn hơn hoặc bằng thời điểm hiện tại, hệ thống hiển thị thông báo lỗi.
  3. Nếu thời điểm kết thúc nộp đơn đã qua, hệ thống mở cửa sổ hiển thị danh sách đơn đăng ký.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Start
- Kích hoạt: nút Start trên Cuộc thi nhân viên
- Ai được chạy: Contest Organizer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Đã xác nhận.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có loại bình chọn và loại bình chọn mới khác với loại bình chọn hiện tại thì báo lỗi "You cannot change the vote type after votes have been cast." [Code]
  2. Hệ thống cập nhật trạng thái thành Đang diễn ra [Code]
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành Đang diễn ra; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reset to New
- Kích hoạt: nút Reset to New trên Cuộc thi nhân viên
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Hủy.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái về Mới.
  2. Hệ thống kiểm tra nếu có thay đổi loại bình chọn khi đã có bình chọn, nếu vi phạm sẽ báo lỗi "You cannot change the vote type after votes have been cast."
  3. Hệ thống cập nhật mã chuỗi và tạo hoặc cập nhật chuỗi số định danh cho Cuộc thi nhân viên.
  4. Hệ thống cập nhật công ty nếu có thay đổi.
- Dữ liệu tự lấy: -
- Kết quả: trạng thái đổi thành Mới; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Cuộc thi nhân viên
- Ai được chạy: Contest Organizer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái khác Đang diễn ra.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có dữ liệu bình chọn và loại bình chọn bị thay đổi thì báo lỗi "You cannot change the vote type after votes have been cast."
  2. Hệ thống cập nhật trạng thái thành Kết thúc.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi giá trị thành Kết thúc; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Cuộc thi nhân viên
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Mới.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu loại bình chọn có trong dữ liệu gửi đến và khác với loại bình chọn hiện tại của cuộc thi khi đã có lượt bình chọn, hệ thống báo "You cannot change the vote type after votes have been cast."
  2. Hệ thống cập nhật trạng thái thành Đã xác nhận.
  3. Hệ thống cập nhật Chuỗi.
  4. Nếu có mã chuỗi trong dữ liệu gửi đến, hệ thống cập nhật thông tin chuỗi cho cuộc thi.
  5. Hệ thống cập nhật công ty cho chuỗi nếu có.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Cuộc thi nhân viên
- Ai được chạy: Contest Organizer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái không thuộc (Đã xác nhận, Đang diễn ra)
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Hủy
  2. Hệ thống kiểm tra nếu có thay đổi loại bình chọn khi đã có lượt bình chọn, nếu vi phạm hệ thống báo "You cannot change the vote type after votes have been cast."
  3. Hệ thống cập nhật mã số thứ tự nếu có thay đổi mã số thứ tự
  4. Hệ thống cập nhật công ty nếu có thay đổi công ty
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi giá trị thành Hủy; sinh không có chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: nếu đã có lượt bình chọn và loại bình chọn thay đổi, hệ thống báo "You cannot change the vote type after votes have been cast."
- Các bước xử lý:
  1. Kiểm tra nếu có lượt bình chọn và loại bình chọn thay đổi thì dừng xử lý và báo lỗi.
  2. Cập nhật Chuỗi nếu có thay đổi.
  3. Cập nhật mã số tự động cho Cuộc thi nhân viên nếu có thay đổi mã số tự động.
  4. Cập nhật Công ty nếu có thay đổi.
- Dữ liệu tự lấy: không có
- Kết quả: Chuỗi thay đổi; mã số tự động thay đổi; Công ty thay đổi; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống tạo một bản ghi trong chuỗi số dựa trên mã chuỗi và công ty của Cuộc thi nhân viên.
  2. Hệ thống gán ID của chuỗi số vừa tạo vào trường ID chuỗi của Cuộc thi nhân viên.
  3. Hệ thống thực hiện tạo mới Cuộc thi nhân viên với các dữ liệu bổ sung.
- Dữ liệu tự lấy: ID chuỗi lấy từ chuỗi số được tạo mới
- Kết quả: Cuộc thi nhân viên ở trạng thái Mới; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Bắt đầu bình chọn, Kết thúc bình chọn, Có bình chọn, Ngày bắt đầu | "%s cannot be set before %s." | [?] |
| Bấm nút action_view_entries | "The contest is still open for submissions. You can view the entries after the submission deadline." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên | Mới | Có thể chỉnh sửa |
| Danh mục | Mới | Có thể chỉnh sửa |
| Người phụ trách | Mới | Có thể chỉnh sửa |
| Mô tả ngắn | Mới | Có thể chỉnh sửa |
| Giới thiệu | Mới | Có thể chỉnh sửa |
| Ngày bắt đầu | Mới | Có thể chỉnh sửa |
| Bắt đầu nộp bài | Mới | Có thể chỉnh sửa |
| Phòng ban | Mới | Có thể chỉnh sửa |
| Mẫu Email | Mới | Có thể chỉnh sửa |
| Mã chuỗi | Mới | Có thể chỉnh sửa |
| Múi giờ | Mới | Có thể chỉnh sửa |
| Số bài dự thi tối đa | Mới | Có thể chỉnh sửa |
| Số ảnh tối thiểu | Mới | Có thể chỉnh sửa |
| Số ảnh tối đa | Mới | Có thể chỉnh sửa |
| Dung lượng ảnh tối đa | Mới | Có thể chỉnh sửa |
| Có bình chọn | Mới | Có thể chỉnh sửa |
| Phương thức bình chọn | Mới | Có thể chỉnh sửa |
| Bình chọn riêng tư | Mới | Có thể chỉnh sửa |
| Loại bình chọn | Mới | Có thể chỉnh sửa |
| Cho phép bình luận các bài dự thi | Mới | Có thể chỉnh sửa |
| Bắt đầu bình chọn | Mới | Có thể chỉnh sửa |
| Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Lý do | - | Khóa khi luôn khóa trên một số màn hình |
| Ẩn trên cổng thông tin | - | Khóa khi không Có thể chỉnh sửa |

Chi tiết điều kiện:
*   Các trường như Tên, Danh mục, Người phụ trách, Mô tả ngắn, Giới thiệu, Ngày bắt đầu, Bắt đầu nộp bài, Phòng ban, Mẫu Email, Mã chuỗi, Múi giờ, Số bài dự thi tối đa, Số ảnh tối thiểu, Số ảnh tối đa, Dung lượng ảnh tối đa, Có bình chọn, Phương thức bình chọn, Bình chọn riêng tư, Loại bình chọn, Cho phép bình luận các bài dự thi và Bắt đầu bình chọn bị khóa khi Trạng thái khác Mới và không Có thể chỉnh sửa.
*   Trường Công ty không cho phép chỉnh sửa thủ công.
*   Trường Lý do bị khóa khi luôn khóa trên một số màn hình.
*   Trường Ẩn trên cổng thông tin bị khóa khi không Có thể chỉnh sửa.

Xóa chứng từ:
*   Chưa xác định [?] trạng thái nào được phép xóa chứng từ.

Lưu ý:
> **Quan trọng:** Hệ thống không cho phép thay đổi Phương thức bình chọn sau khi đã có lượt bình chọn.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi tạo hoặc cập nhật Cuộc thi nhân viên, hệ thống thực hiện tạo hoặc ghi dữ liệu vào trình tự số.

Chưa xác định [?] các chứng từ phát sinh sang kế toán, kho, dự án hoặc lương từ hành động này.

## Báo cáo liên quan

Vị trí mở báo cáo
Người dùng mở báo cáo từ danh sách Cuộc thi nhân viên.

Quyền xem
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ các bản ghi Cuộc thi nhân viên.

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
| user | có | - | - | - |
| Contest Organizer | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng cơ bản có quyền xem các bản ghi có trạng thái là Đang tiến hành hoặc Hoàn thành, đồng thời thuộc phòng ban của nhân viên hoặc không có phòng ban. Người dùng thuộc nhóm Người dùng thi tuyển có quyền xem bản ghi thuộc sở hữu của chính họ. Người dùng thuộc nhóm Người dùng thi tuyển có quyền tạo, chỉnh sửa và xóa bản ghi thuộc sở hữu của chính họ nếu trạng thái khác Hoàn thành. Người dùng thuộc nhóm Quản trị viên thi tuyển có quyền quản trị toàn bộ bản ghi.

Quy tắc lọc bản ghi áp dụng cho mọi người trong nhóm tương ứng. Hệ thống gộp quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi để xác định quyền hạn cuối cùng. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi các quy tắc nhóm chỉ cần thỏa mãn một quy tắc. Hệ thống có trường Công ty và áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các nút và menu được ẩn hoặc hiển thị dựa trên nhóm quyền của người dùng. Hệ thống thực hiện các chức năng vượt phân quyền cho các hành động Tạo và Chỉnh sửa.

Vai trò Quản trị viên thi tuyển có quyền quản trị toàn bộ bản ghi [?].
Vai trò Người dùng thi tuyển có quyền quản lý bản ghi cá nhân [?].
Vai trò Người dùng cơ bản có quyền xem bản ghi công khai [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Tất cả bài dự thi | Danh sách dòng con của chứng từ | Bài dự thi |
| Bài dự thi | Danh sách dòng con của chứng từ | Bài dự thi |
| Người chiến thắng | Danh sách dòng con của chứng từ | Bài dự thi |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-027 | Hệ thống sử dụng quyền hệ thống để tạo số thứ tự cho các bản ghi mới trong quy trình thi đấu. | Việc sử dụng quyền hệ thống đảm bảo việc tạo số thứ tự không bị gián đoạn bởi các hạn chế về quyền truy cập của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_contest.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo khi xử lý số thứ tự. |
| HT-NS-028 | Hệ thống ngăn chặn việc thay đổi Loại bỏ phiếu khi đã có lượt bình chọn. Hệ thống tự động tạo và gán mã số thứ tự cho cuộc thi khi cập nhật mã số thứ tự, và sử dụng quyền hệ thống để cập nhật hoặc tạo mới mã số thứ tự. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_contest.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-029 | Trường Cho phép nhân viên đánh giá đang không xuất hiện trên bất kỳ giao diện nào. | Trường này không ảnh hưởng đến dữ liệu hoặc quy trình nghiệp vụ vì không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_contest.md#trường) | Giữ nguyên vì đây có thể là trường dùng cho logic xử lý ngầm hoặc chưa được đưa vào giao diện. |
| HT-NS-030 | ... | ... | Thấp | ... | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_contest.md#trường) | ... |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_contest.md](../../_tech/nhan_su_luong/hr_contest.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
