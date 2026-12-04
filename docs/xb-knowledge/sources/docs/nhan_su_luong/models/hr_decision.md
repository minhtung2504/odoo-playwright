---
title: Quyết định
linh_vuc: -
loai: chung_tu
model: hr.decision
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Quyết định

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ dùng để thực hiện các quyết định khen thưởng và kỷ luật cho nhân viên.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới chứng từ, nhấn Apply để áp dụng thiết lập, nhấn Submit để gửi yêu cầu và thực hiện các bước xác nhận, phê duyệt.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Các nút bao gồm Apply, Generate Lines, Submit, Confirm, Approve, Set to Draft và Cancel.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Quyết định: Nút Generate Lines có tác dụng gì?
Cách hỏi khác: Nút Generate Lines làm gì?; Chức năng của nút Generate Lines
Nút này dùng để tạo các dòng dữ liệu cho chứng từ. Hệ thống sẽ kiểm tra công ty, xác định danh sách nhân viên dựa trên phạm vi áp dụng và cập nhật dữ liệu cho các dòng mới. Nút này chỉ hiển thị khi chứng từ không ở trạng thái Nháp. Xem mục Generate Lines.

#### Quyết định: Tại sao không thể nhấn nút Submit khi chứng từ đang ở trạng thái Nháp?
Cách hỏi khác: Tại sao không bấm được nút Submit?; Lỗi không bấm được Submit
Hệ thống quy định nút Submit chỉ hiển thị khi chứng từ không ở trạng thái Nháp. Xem mục Submit.

#### Quyết định: Làm thế nào để hủy một quyết định?
Cách hỏi khác: Cách hủy quyết định; Làm sao để hủy?
Hệ thống sẽ xác định loại quyết định để thực hiện hành động hủy cho các dòng liên quan và cập nhật trạng thái Quyết định thành Hủy. Điều kiện là trạng thái hiện tại không thuộc các trạng thái Chờ xác nhận, Chờ phê duyệt, Xác nhận. Xem mục Cancel.

#### Quyết định: Nút Approve thực hiện những hành động gì?
Cách hỏi khác: Nút Approve làm gì?; Chức năng nút Approve
Nút này thực hiện phê duyệt cho các dòng đang ở trạng thái chờ phê duyệt và cập nhật trạng thái quyết định thành xác nhận. Điều kiện trước là các tiểu bang không thuộc trạng thái chờ phê duyệt. Xem mục Approve.

#### Quyết định: Tại sao hệ thống báo lỗi "Data line not found" khi nhấn Submit?
Cách hỏi khác: Lỗi Data line not found; Tại sao báo Data line not found?
Hệ thống báo lỗi này vì không tìm thấy các dòng dữ liệu (dòng khen thưởng hoặc dòng kỷ luật) trong chứng từ. Xem mục Submit.

#### Quyết định: Làm thế nào để xác nhận một quyết định?
Cách hỏi khác: Cách xác nhận quyết định; Làm sao để xác nhận?
Hệ thống sẽ lọc các dòng tương ứng với loại quyết định đang ở trạng thái chờ xác nhận, thực hiện xác nhận cho các dòng đó và cập nhật trạng thái quyết định sang chờ phê duyệt. Điều kiện là các tiểu bang không thuộc trạng thái chờ xác nhận. Xem mục Confirm.

#### Quyết định: Các trường thông tin nào được tự động lấy từ bản ghi Quyết định khi nhấn nút Apply?
Cách hỏi khác: Nút Apply lấy dữ liệu từ đâu?; Các trường tự điền khi Apply?
Hệ thống lấy danh sách nhân viên từ trường Nhân viên và gán các thông tin mặc định cho dòng dữ liệu bao gồm: Phòng ban, Công việc, Quản lý, Người phê duyệt, Tên, Số quyết định, Ngày yêu cầu, Ghi chú, Điều chỉnh lương, Lựa chọn điều chỉnh lương, Số ngày điều chỉnh lương, Căn cứ điều chỉnh lương và Hành động máy chủ. Nếu loại quyết định là Khen thưởng, hệ thống cập nhật thêm Loại khen thưởng và Hành động vinh danh.
Xem mục Nút bấm và chức năng > Apply.

#### Quyết định: Hệ thống kiểm tra điều kiện gì trước khi cho phép nhấn nút Approve?
Cách hỏi khác: Điều kiện phê duyệt là gì?; Kiểm tra trước khi Approve?
Hệ thống kiểm tra các tiểu bang không thuộc trạng thái chờ phê duyệt. Nếu không thỏa mãn, hệ thống báo "Department in lines must be the same with department in the decision !". Ngoài ra, nếu loại đơn là phòng ban, hệ thống kiểm tra phòng ban của các dòng khen thưởng hoặc kỷ luật phải trùng với phòng ban trong quyết định.
Xem mục Nút bấm và chức nhận > Approve.

#### Quyết định: Khi nhấn nút Confirm, hệ thống xử lý các dòng dữ liệu như thế nào?
Cách hỏi khác: Xác nhận quyết định như thế nào?; Confirm xử lý gì?
Hệ thống lọc các dòng khen thưởng có trạng thái chờ xác nhận nếu loại quyết định là khen thưởng. Nếu loại quyết định không phải khen thưởng, hệ thống lọc các dòng kỷ luật có trạng thái chờ xác nhận. Sau đó, hệ thống thực hiện xác nhận cho các dòng đã lọc và cập nhật trạng thái quyết định sang chờ phê duyệt.
Xem mục N nút bấm và chức năng > Confirm.

#### Quyết định: Làm thế nào để đưa một quyết định đã hủy hoặc đang chờ xác nhận về trạng thái bản thảo?
Cách hỏi khác: Cách đưa về bản thảo; Set to Draft như thế nào?
Nhấn nút Set to Draft khi chứng từ ở trạng thái chờ xác nhận hoặc trạng thái hủy. Hệ thống sẽ lọc các dòng liên quan đến khen thưởng hoặc kỷ luật có trạng thái là chờ xác nhận hoặc hủy để chuyển về bản thảo, đồng thời cập nhật trạng thái của Quyết định về bản thảo.
Xem mục Nút bấm và chức năng > Set to Draft.

#### Quyết định: Ai có quyền thực hiện các thao tác trên hệ thống?
Cách hỏi khác: Ai được phép làm?; Phân quyền cho nút bấm?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập vào menu Employees ‣ Reward & Discipline để thực hiện các thiết lập liên quan đến quyết định khen thưởng và kỷ luật.

Các danh mục cần khai báo trước khi sử dụng:
*   Loại khen thưởng
*   Hình thức khen thưởng
*   Loại vi phạm
*   Hình thức kỷ luật
*   Công ty
*   Phòng ban
*   Người phê duyệt
*   Người đánh giá
*   Hành động

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Nhấn nút Apply để bắt đầu quy trình.
2. Nhấn nút Generate Lines để tạo các dòng dữ liệu. Nút này chỉ hiển thị khi chứng từ không ở trạng thái Nháp.
3. Nhấn nút Submit để gửi yêu cầu. Nút này chỉ hiển thị khi chứng từ không ở trạng thái Nháp.
4. Nhấn nút Confirm để xác nhận. Nút này chỉ hiển thị khi chứng từ không ở trạng thái Chờ xác nhận.
5. Nhấn nút Approve để phê duyệt. Nút này chỉ hiển thị khi chứng từ không ở trạng thái Chờ phê duyệt.
6. Nhấn nút Set to Draft để đưa chứng từ về trạng thái Nháp. Nút này chỉ hiển thị khi chứng từ không ở trạng thái Chờ xác nhận và Hủy.
7. Nhấn nút Cancel để hủy chứng từ. Nút này chỉ hiển thị khi chứng từ không ở trạng thái Chờ xác nhận, Chờ phê duyệt và Xác thực.

Các hành động chuyển đổi trạng thái chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Award Decision hoặc Disciplinesss Decision.
2. Nhấn nút tạo mới để khởi tạo chứng từ.
3. Nhập các thông tin bắt buộc gồm: Mô tả, Ngày khen thưởng, Trừ lương.
4. Nhấn nút Apply để áp dụng các thiết lập ban đầu.
5. Nhấn nút Submit để chuyển trạng thái chứng từ.
Kết quả: Hệ thống tạo mới chứng từ và chuyển sang trạng thái chờ duyệt.

### Xác nhận
1. Chọn chứng từ ở trạng thái chờ xác nhận.
2. Nhấn nút Confirm.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang xác nhận.

### Phê duyệt
1. Chọn chứng từ ở trạng thái chờ phê duyệt.
2. Nhấn nút Approve.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang phê duyệt.

### Hủy
1. Chọn chứng từ ở trạng thái chờ xác nhận, chờ phê duyệt hoặc đã xác thực.
2. Nhấn nút Cancel.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang hủy.

### Đưa về bản thảo
1. Chọn chứng từ ở trạng thái chờ xác nhận hoặc trạng thái hủy.
2. Nhấn nút Set to Draft.
Kết quả: Hệ thống chuyển trạng thái chứng từ về bản thảo.

### Tạo dòng
1. Chọn chứng từ ở trạng thái không phải bản thảo.
2. Nhấn nút Generate Lines.
Kết quả: Hệ thống tạo các dòng cho chứng từ.

## Kịch bản minh họa

Người dùng tạo một bản ghi Quyết định với loại quyết định là Khen thưởng và phạm vi áp dụng cho Phòng ban.

1. Người dùng nhấn nút Apply để bắt đầu quy trình.
2. Người dùng nhấn nút Generate Lines. Hệ thống kiểm tra công ty của bản ghi và thông báo nếu không khớp với công ty của người dùng.
3. Hệ thống xóa các bản ghi hiện tại trong danh sách Khen thưởng và Kỷ luật.
4. Hệ thống xác định danh sách nhân viên thuộc phòng ban và công ty của bản ghi.
5. Hệ thống cập nhật các thông tin chung cho các dòng mới gồm: Mã nhân viên, Phòng ban, Chức danh, Quản lý, Người phê duyệt, Tên, Số quyết định, Ngày yêu cầu, Ghi chú, Điều chỉnh lương, Tùy chọn điều chỉnh lương, Số ngày điều chỉnh, Căn cứ điều chỉnh lương, Hành động máy chủ.
6. Hệ thống cập nhật thêm Loại khen thưởng và Hành động vinh danh cho các dòng dữ liệu.
7. Hệ thống cập nhật trường Khen thưởng, Kỷ luật và sinh các dòng dữ liệu mới.
8. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Phạm vi áp dụng: Phòng ban
- Loại quyết định: Khen thưởng
- Số ngày điều chỉnh lương: 30 ngày
- Căn cứ điều chỉnh lương: Thành tích xuất sắc tháng 10

### Kịch bản gửi và phê duyệt quyết định
Người dùng thực hiện gửi yêu cầu và phê duyệt cho một quyết định đã có dòng dữ liệu.

1. Người dùng nhấn nút Submit.
2. Hệ thống kiểm tra sự tồn tại của các dòng dữ liệu khen thưởng hoặc kỷ luật.
3. Hệ thống kiểm tra sự đồng bộ dữ liệu giữa các trường: tên, số quyết định, ngày yêu cầu, ghi chú, người phê duyệt, loại khen thưởng, hành động vinh danh.
4. Hệ thống thực thi hành động Submit cho các dòng dữ liệu, cập nhật trạng thái Quyết định sang Chờ xác nhận và lập lịch hoạt động cho người soát xét.
5. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.
6. Người quản lý nhấn nút Approve.
7. Hệ thống kiểm tra phòng ban của các dòng khen thưởng phải trùng với phòng ban trong quyết định.
8. Hệ thống lọc các dòng đang ở trạng thái chờ phê duyệt và thực hiện phê duyệt.
9. Hệ thống cập nhật trạng thái quyết định thành xác nhận và đưa vào danh sách hoàn thành.
10. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

> **Lưu ý:** Các hành động chuyển đổi trạng thái chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (26 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mô tả | Description | Nhập tên của quyết định hoặc văn bản. | Tùy chỉnh Xboss |
| Kiểu | Type | Chọn loại hình văn bản. | Tùy chỉnh Xboss |
| Quyết định số | Decision No | Ghi lại số hiệu của quyết định. | Tùy chỉnh Xboss |
| Ngày khen thưởng | Award Date | Chọn ngày thực hiện khen thưởng. | Tùy chỉnh Xboss |
| Bình luận của người quản lý | Manager Comments | Nhập ý kiến hoặc nhận xét của quản lý. | Tùy chỉnh Xboss |
| Loại khen thưởng | Award Type | Chọn loại hình khen thưởng. | Tùy chỉnh Xboss |
| Hình thức khen thưởng | Honour Action | Chọn hình thức khen thưởng cụ thể. | Tùy chỉnh Xboss |
| Khen thưởng | Awards | Danh sách các nội dung khen thưởng. | Tùy chỉnh Xboss |
| Loại vi phạm | Violation Type | Chọn loại vi phạm. | Tùy chỉnh Xboss |
| Hình thức kỷ luật | Corrective Action | Chọn hình thức kỷ luật. | Tùy chỉnh Xboss |
| Kỷ luật | Disciplines | Danh sách các hình thức kỷ luật. | Tùy chỉnh Xboss |
| Ngày có hiệu lực | Effective Date | Chọn ngày bắt đầu có hiệu lực. | Tùy chỉnh Xboss |
| Ngày hết hạn | Expired Date | Chọn ngày hết hạn của quyết định. | Tùy chỉnh Xboss |
| Đối tượng áp dụng | Apply For | Chọn đối tượng áp dụng quyết định. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Phòng ban | Department | Chọn phòng ban liên quan. | Tùy chỉnh Xboss |
| Nhân viên | Employees | Chọn danh sách nhân viên liên quan. | Tùy chỉnh Xboss |
| Người phê duyệt | Approver | Chọn người phê duyệt văn bản. | Tùy chỉnh Xboss |
| Người đánh giá | Reviewer | Chọn người đánh giá nội dung. | Tùy chỉnh Xboss |
| Điều chỉnh lương | Salary Adjustment | Chọn hình thức điều chỉnh lương. | Tùy chỉnh Xboss |
| Trừ lương | Salary Deduction | Chọn phương thức trừ lương. | Tùy chỉnh Xboss |
| Số ngày | Days | Nhập số ngày điều chỉnh lương. | Tùy chỉnh Xboss |
| Số tiền | Amount | - | Tùy chỉnh Xboss |
| Dựa trên | Based On | Chọn căn cứ điều chỉnh lương. | Tùy chỉnh Xboss |
| Hành động | Action | Chọn hành động hệ thống. | Tùy chỉnh Xboss |
| Các tiểu bang | States | Chọn trạng thái hiện tại của văn bản. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mô tả | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Kiểu | Người dùng nhập | mặc định Khen thưởng; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Quyết định số | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Ngày khen thưởng | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Bình luận của người quản lý | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Loại khen thưởng | Người dùng nhập | điền khi đổi Kiểu, Đối tượng áp dụng | Khi Kiểu là Khen thưởng | Khóa khi Các tiểu bang khác draft |
| Hình thức khen thưởng | Người dùng nhập | điền khi đổi Kiểu, Đối tượng áp dụng | - | Khóa khi Các tiểu bang khác draft |
| Khen thưởng | Người dùng nhập | điền khi đổi Kiểu, Đối tượng áp dụng | - | Luôn sửa được |
| Loại vi phạm | Người dùng nhập | điền khi đổi Kiểu, Đối tượng áp dụng | Khi Kiểu là Kỷ luật | Khóa khi Các tiểu bang khác draft |
| Hình thức kỷ luật | Người dùng nhập | điền khi đổi Kiểu, Đối tượng áp dụng | - | Khóa khi Các tiểu bang khác draft |
| Kỷ luật | Người dùng nhập | điền khi đổi Kiểu, Đối tượng áp dụng | - | Luôn sửa được |
| Ngày có hiệu lực | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Ngày hết hạn | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Đối tượng áp dụng | Người dùng nhập | mặc định Công ty | Luôn bắt buộc trên màn hình | Khóa khi Các tiểu bang khác draft |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc trên màn hình | Khóa khi Các tiểu bang khác draft |
| Phòng ban | Người dùng nhập | - | Khi Đối tượng áp dụng là Phòng ban | Khóa khi Các tiểu bang khác draft |
| Nhân viên | Người dùng nhập | điền khi đổi Kiểu, Đối tượng áp dụng | Khi Đối tượng áp dụng là Nhân viên | Khóa khi Các tiểu bang khác draft |
| Người phê duyệt | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Người đánh giá | Người dùng nhập | - | - | Khóa khi Các tiểu bang khác draft |
| Điều chỉnh lương | Người dùng nhập | mặc định none; điền khi đổi Hình thức kỷ luật; điền khi đổi Hình thức khen thưởng | - | Luôn sửa được |
| Trừ lương | Người dùng nhập | mặc định fix_amount; điền khi đổi Hình thức kỷ luật; điền khi đổi Hình thức khen thưởng | Luôn bắt buộc | Khóa khi Các tiểu bang khác draft |
| Số ngày | Người dùng nhập | điền khi đổi Hình thức kỷ luật; điền khi đổi Hình thức khen thưởng | Khi Trừ lương là salary_day | Khóa khi Các tiểu bang khác draft |
| Số tiền | Người dùng nhập | điền khi đổi Hình thức kỷ luật; điền khi đổi Hình thức khen thưởng | Khi Trừ lương là fix_amount | Khóa khi Các tiểu bang khác draft |
| Dựa trên | Người dùng nhập | điền khi đổi Hình thức kỷ luật; điền khi đổi Hình thức khen thưởng | Khi Trừ lương là salary_day | Khóa khi Các tiểu bang khác draft |
| Hành động | Người dùng nhập | điền khi đổi Hình thức kỷ luật; điền khi đổi Hình thức khen thưởng | - | Khóa khi luôn khóa trên một số màn hình |
| Các tiểu bang | Hệ thống điền | mặc định draft | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Kiểu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khen thưởng | Nhận thưởng |
| Kỷ luật | Nhận kỷ luật |

Giá trị của Đối tượng áp dụng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Công ty | Áp dụng cho công ty |
| Phòng ban | Áp dụng cho phòng ban |
| Nhân viên | Áp dụng cho nhân viên |

Giá trị của Dựa trên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lương cơ bản | Tính toán dựa trên lương cơ bản |
| Lương tổng | Tính toán dựa trên lương tổng |

## Giá trị tự động điền

Lúc tạo mới:
- Kiểu: mặc định Khen thưởng; mặc định theo màn hình hoặc nút mở chứng từ
- Ngày khen thưởng: mặc định tính lúc tạo mới [Code]
- Đối tượng áp dụng: mặc định Công ty
- Công ty: mặc định tính lúc tạo mới [Code]
- Điều chỉnh lương: mặc định none; điền khi đổi Hình thức kỷ luật; điền khi đổi Hình thức khen thưởng
- Trừ lương: mặc định fix_amount; điền khi đổi Hình thức kỷ luật; điền khi đổi Hình thức khen thưởng
- Các tiểu bang: mặc định draft

Khi chọn hoặc đổi trường trên form:
- Khi đổi Hình thức kỷ luật: hệ thống điền Điều chỉnh lương, Trừ lương, Số tiền, Dựa trên, Số ngày, Hành động
- Khi đổi Hình thức khen thưởng: hệ thống điền Điều chỉnh lương, Trừ lương, Số tiền, Dựa trên, Số ngày, Hành động
- Khi đổi Kiểu, Đối tượng áp dụng: hệ thống điền Khen thưởng, Loại khen thưởng, Hình thức kỷ luật, Kỷ luật, Nhân viên, Hình thức khen thưởng, Loại vi phạm

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Apply | luôn hiện | - | Tùy chỉnh Xboss | có |
| Generate Lines | ẩn khi Các tiểu bang không thuộc [draft] | - | Tùy chỉnh Xboss | có |
| Submit | ẩn khi Các tiểu bang không thuộc [draft] | - | Tùy chỉnh Xboss | có |
| Confirm | ẩn khi Các tiểu bang không thuộc [to_confirm] | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Các tiểu bang không thuộc [to_approve] | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Các tiểu bang không thuộc [to_confirm, to_approve, validate] | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Các tiểu bang không thuộc [to_confirm, cancel] | - | Tùy chỉnh Xboss | có |

#### Generate Lines
- Kích hoạt: nút Generate Lines trên Quyết định
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái phải là Dự thảo. Thiếu thì hệ thống báo "You cannot generate lines which is not draft !"
- Các bước xử lý:
  1. Kiểm tra công ty của bản ghi có khớp với công ty của người dùng hiện tại không. Nếu không khớp, hệ thống báo "Please switch to [Tên công ty]!"
  2. Xóa các bản ghi hiện tại trong danh sách Khen thưởng và Kỷ luật.
  3. Xác định danh sách nhân viên dựa trên phạm vi áp dụng:
     - Nếu áp dụng cho Công ty: lấy toàn bộ nhân viên thuộc công ty của bản ghi.
     - Nếu áp dụng cho Phòng ban: lấy nhân viên thuộc phòng ban của bản ghi và thuộc công ty của bản ghi.
     - Nếu áp dụng cho Nhân viên: mở cửa sổ chọn nhân viên.
  4. Cập nhật dữ liệu cho các dòng mới dựa trên danh sách nhân viên đã xác định:
     - Gán các thông tin chung: Mã nhân viên, Phòng ban, Chức danh, Quản lý, Người phê duyệt, Tên, Số quyết định, Ngày yêu cầu, Ghi chú, Điều chỉnh lương, Tùy chọn điều chỉnh lương, Số ngày điều chỉnh, Căn cứ điều chỉnh lương, Hành động máy chủ.
     - Nếu loại quyết định là Khen thưởng: cập nhật thêm Loại khen thưởng, Hành động vinh danh.
- Dữ liệu tự lấy: các trường thông tin lấy từ bản ghi Quyết định
- Kết quả: cập nhật trường Khen thưởng, Kỷ luật; sinh các dòng dữ liệu mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Submit
- Kích hoạt: nút Submit trên Quyết định
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc [draft].
- Các bước xử lý:
  1. Hệ thống kiểm tra sự tồn tại của các dòng dữ liệu (dòng khen thưởng hoặc dòng kỷ luật). Nếu không có dữ liệu, hệ thống báo "Data line not found".
  2. Hệ thống kiểm tra sự đồng bộ dữ liệu giữa các trường: tên, số quyết định, ngày yêu cầu, ghi chú, người phê duyệt. Đối với loại khen thưởng, kiểm tra thêm loại khen thưởng, hành động vinh danh. Đối với loại kỷ luật, kiểm tra thêm loại vi phạm, hành động khắc phục, ngày có hiệu lực, ngày hết hạn.
  3. Nếu dữ liệu không đồng bộ, hệ thống báo "Data out of sync! Please re-generate lines".
  4. Hệ thống thực thi hành động Submit cho các dòng dữ liệu.
  5. Hệ thống cập nhật trạng thái Quyết định sang Chờ xác nhận.
  6. Hệ thống cập nhật hoạt động:
     - Nếu trạng thái là Chờ xác nhận, hệ thống lập lịch hoạt động cho người soát xét.
     - Nếu trạng thái là Chờ phê duyệt, hệ thống gửi phản hồi hoạt động và lập lịch hoạt động cho người phê duyệt.
     - Nếu trạng thái là Đã xác nhận, hệ thống cập nhật trạng thái hoàn thành.
     - Nếu trạng thái là Dự thảo hoặc Đã hủy, hệ thống xóa các hoạt động liên quan.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Chờ xác nhận; sinh hoạt động theo cấu hình; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật hoạt động (lập lịch, phản hồi, xóa hoạt động)
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Quyết định
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc trạng thái chờ phê duyệt. Nếu không thỏa mãn hệ thống báo "Department in lines must be the same with department in the decision !"
- Các bước xử lý:
  1. Kiểm tra nếu loại đơn là phòng ban, hệ thống kiểm tra phòng ban của các dòng khen thưởng hoặc kỷ luật phải trùng với phòng ban trong quyết định.
  2. Lọc các dòng khen thưởng hoặc kỷ luật đang ở trạng thái chờ phê duyệt.
  3. Thực hiện phê duyệt cho các dòng đã lọc.
  4. Cập nhật trạng thái quyết định thành xác nhận.
  5. Cập nhật hoạt động:
    - Nếu trạng thái là chờ xác nhận: lập lịch hoạt động cho người soát xét.
    - Nếu trạng thái là chờ phê duyệt: gửi phản hồi hoạt động và lập lịch hoạt động cho người phê duyệt.
    - Nếu trạng thái là xác nhận: đưa vào danh sách hoàn thành.
    - Nếu trạng thái là nháp hoặc hủy: xóa hoạt động liên quan đến xác nhận và phê duyệt.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành xác nhận; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter, gửi phản hồi hoạt động, lập lịch hoạt động
- Hoàn tác: không hoàn tác được

#### Apply
- Kích hoạt: nút Apply trên Quyết định
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách nhân viên từ trường Nhân viên
  2. Hệ thống tạo các dòng dữ liệu cho từng nhân viên trong danh sách
  3. Hệ thống gán các thông tin mặc định cho dòng dữ liệu bao gồm: Phòng ban, Công việc, Quản lý, Người phê duyệt, Tên, Số quyết định, Ngày yêu cầu, Ghi chú, Điều chỉnh lương, Lựa chọn điều chỉnh lương, Số ngày điều chỉnh lương, Căn cứ điều chỉnh lương và Hành động máy chủ
  4. Nếu loại quyết định là Khen thưởng, hệ thống cập nhật thêm Loại khen thưởng và Hành động vinh danh
  5. Hệ thống cập nhật trường Khen thưởng và Kỷ luật
- Dữ liệu tự lấy: Nhân viên lấy từ trường Nhân viên
- Kết quả: cập nhật trường Khen thưởng; cập nhật trường Kỷ luật
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Quyết định
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không thuộc [to_confirm, cancel]
- Các bước xử lý:
  1. Hệ thống lọc các dòng liên quan đến khen thưởng (award) hoặc kỷ luật (discipline) có trạng thái là [to_confirm, cancel]
  2. Hệ thống thực hiện chuyển trạng thái các dòng này về bản thảo
  3. Hệ thống cập nhật trạng thái của Quyết định về bản thảo
  4. Hệ thống cập nhật hoạt động (activity)
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái Quyết định đổi thành bản thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; gọi hệ thống ngoài (activity_unlink, activity_feedback, activity_schedule)
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Quyết định
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Các tiểu bang không thuộc trạng thái chờ xác nhận.
- Các bước xử lý:
  1. Hệ thống lọc các dòng khen thưởng có trạng thái chờ xác nhận nếu loại quyết định là khen thưởng.
  2. Hệ thống lọc các dòng kỷ luật có trạng thái chờ xác nhận nếu loại quyết định không phải khen thưởng.
  3. Hệ thống thực hiện xác nhận cho các dòng đã lọc.
  4. Hệ thống cập nhật trạng thái quyết định sang chờ phê duyệt.
  5. Hệ thống cập nhật hoạt động:
     - Nếu quyết định ở trạng thái chờ xác nhận, hệ thống gửi thông báo hoạt động cho người soát xét.
     - Nếu quyết định ở trạng thái chờ phê duyệt, hệ thống gửi phản hồi hoạt động và gửi thông báo hoạt động cho người phê duyệt.
     - Nếu quyết định ở trạng thái đã xác nhận, hệ thống thực hiện các xử lý hoàn tất.
     - Nếu quyết định ở trạng thái dự thảo hoặc hủy, hệ thống xóa các thông báo hoạt động liên quan.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành chờ phê duyệt; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Quyết định
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không thuộc các trạng thái chờ xác nhận, chờ phê duyệt, xác nhận.
- Các bước xử lý:
  1. Hệ thống xác định loại quyết định để lấy danh sách các dòng liên quan.
  2. Hệ thống thực hiện hành động hủy cho các dòng liên quan.
  3. Hệ thống cập nhật trạng thái của Quyết định thành Hủy.
  4. Hệ thống cập nhật hoạt động liên quan:
     - Nếu quyết định ở trạng thái Dự thảo hoặc Hủy, hệ thống xóa các hoạt động chờ xác nhận.
     - Nếu quyết định ở trạng thái Chờ xác nhận và có người soát xét, hệ thống lập lịch hoạt động cho người soát xét.
     - Nếu quyết định ở trạng thái Chờ phê duyệt, hệ thống gửi phản hồi hoạt động và lập lịch hoạt động cho người phê duyệt nếu có.
     - Nếu quyết định ở trạng thái Xác nhận, hệ thống đưa vào danh sách hoàn thành.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter, gửi email, lập lịch hoạt động
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: không có
- Điều kiện trước: trạng thái phải là Dự thảo. Thiếu thì hệ thống báo "You cannot delete decisions which not in draft !"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Quyết định.
  2. Hệ thống thực hiện xóa Quyết định.
- Dữ liệu tự lấy: không có
- Kết quả: Quyết định bị xóa; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Generate Lines | "You cannot generate lines which is not draft !" | [?] |
| Bấm nút Generate Lines | "Please switch to %s company!" | [?] |
| Bấm nút Submit | "Data line not found" | [?] |
| Bấm nút Submit | "Data out of sync! Please re-generate lines" | [?] |
| Bấm nút Approve | "Department in lines must be the same with department in the decision !" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mô tả | Các tiểu bang khác draft | Khóa |
| Quyết định số | Các tiểu bang khác draft | Khóa |
| Ngày khen thưởng | Các tiểu bang khác draft | Khóa |
| Bình luận của người quản lý | Các tiểu bang khác draft | Khóa |
| Loại khen thưởng | Các tiểu bang khác draft | Khóa |
| Hình thức khen thưởng | Các tiểu bang khác draft | Khóa |
| Loại vi phạm | Các tiểu bang khác draft | Khóa |
| Hình thức kỷ luật | Các tiểu bang khác draft | Khóa |
| Ngày có hiệu lực | Các tiểu bang khác draft | Khóa |
| Ngày hết hạn | Các tiểu bang khác draft | Khóa |
| Đối tượng áp dụng | Các tiểu bang khác draft | Khóa |
| Công ty | Các tiểu bang khác draft | Khóa |
| Phòng ban | Các tiểu bang khác draft | Khóa |
| Nhân viên | Các tiểu bang khác draft | Khóa |
| Người phê duyệt | Các tiểu bang khác draft | Khóa |
| Người đánh giá | Các tiểu bang khác draft | Khóa |
| Trừ lương | Các tiểu bang khác draft | Khóa |
| Số ngày | Các tiểu bang khác draft | Khóa |
| Số tiền | Các tiểu bang khác draft | Khóa |
| Dựa trên | Các tiểu bang khác draft | Khóa |
| Hành động | Luôn khóa trên một số màn hình | Khóa |
| Các tiểu bang | - | Không sửa tay |

Chi tiết thêm/xóa:
Chưa xác định [?]

Xóa chứng từ:
Người dùng chỉ có thể xóa Quyết định khi chứng từ ở trạng thái Dự thảo.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động theo lịch trình (Cron).

Hệ thống không có hành động tự động (Server Action).

Hệ thống không có cấu hình gửi email tự động.

Hệ thống không có các việc cần làm (To-do) tự động.

Hệ thống không có cấu hình theo dõi thay đổi trên chứng từ Quyết định.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng cơ bản có quyền đọc, viết, tạo và xóa đối với quyết định nhân sự.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không có công ty. Hệ thống kiểm tra quyền dựa trên việc gộp quyền mẫu dữ liệu và quy tắc lọc. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Mẫu dữ liệu có trường công ty và áp dụng quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Chức năng cập nhật hoạt động được thực hiện vượt phân quyền. Vai trò người dùng cơ bản có quyền thực hiện các thao tác trên quyết định nhân sự [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Khen thưởng | Danh sách dòng con của chứng từ | Khen thưởng |
| Kỷ luật | Danh sách dòng con của chứng từ | Kỷ luật |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-031 | Hệ thống sử dụng quyền hệ thống để thực hiện các hành động cập nhật hoạt động cho quyết định nhân sự, bao gồm việc lập lịch hoạt động, gửi phản hồi hoạt động và xóa bỏ các hoạt động cũ khi trạng thái thay đổi. | Việc sử dụng quyền hệ thống đảm bảo các hành động này diễn ra đúng quy trình nghiệp vụ cho các trạng thái cụ thay thể như chờ xác nhận, chờ phê duyệt và đã xác nhận. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_decision.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cách xử lý cho phép quyền truy cập đến các hoạt động của người dùng khác khi thực hiện quy trình phê duyệt. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_decision.md](../../_tech/nhan_su_luong/hr_decision.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
