---
title: Phiếu công
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.work.entry.log
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Phiếu công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Phiếu công là chứng từ dùng để quản lý nhật ký chấm công và các bản ghi công việc của nhân viên.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhân sự có quyền đọc ghi tạo và xóa nhật ký chấm công.
- [Quy trình](#quy-trình): Nháp rồi Đã chốt và Đã xác thực hoặc Đã hủy.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Regenerate Work Entries dùng để tạo lại các bản ghi công việc từ ngày bắt đầu đến ngày kết thúc.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi ngày bắt đầu hoặc ngày kết thúc nếu bị trùng lặp với bản ghi hiện có.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống hỗ trợ liên kết với các phân hệ khác qua chức năng tạo lại bút toán công việc.

## Hỏi đáp nhanh

#### Phiếu công: Nút Regenerate Work Entries dùng để làm gì?
Cách hỏi khác: Nút tạo lại danh mục công việc có tác dụng gì?
Nút này dùng để tạo lại danh mục công việc cho giai đoạn được chọn. Hệ thống xóa toàn bộ danh mục công việc hiện tại trong giai đoạn đó và tạo lại mới. Xem mục Tạo lại Phiếu công.

#### Phiếu công: Làm thế nào để cập nhật lại danh mục công việc khi Phiếu công không còn ở trạng thái Nháp?
Cách hỏi khác: Cách làm mới danh mục công việc?
Người dùng nhấn nút Refresh Work Entries khi Phiếu công ở trạng thái khác Nháp. Hệ thống lọc các bản ghi có trạng thái là Nháp và thực hiện tính toán lại nhật ký công việc. Xem mục Làm mới Phiếu công.

#### Phiếu công: Tại sao hệ thống báo lỗi khi lưu thay đổi Ngày bắt đầu hoặc Ngày kết thúc?
Cách hỏi khác: Lỗi trùng lịch làm việc?
Hệ thống báo lỗi khi phát hiện yêu cầu nhật ký công việc cho nhân viên trong khoảng thời gian bị trùng lặp với một bản ghi đã tồn tại. Hệ thống báo: "You've already requested a work log for %(employee_name)s from %(created_start)s to %(created_end)s which overlaps with this period: %(start)s - %(end)s". Xem mục Quy tắc chặn.

#### Phiếu công: Làm thế nào để tạo lại bút toán công việc?
Cách hỏi khác: Cách tạo lại bút toán?
Người dùng thực hiện hành động tạo lại bút toán công việc khi Phiếu công đang ở trạng thái Nháp. Hệ thống kiểm tra điều kiện Hợp đồng phải có dữ liệu để khởi tạo cửa sổ hỗ trợ tính toán và tạo lại các bút toán dựa trên khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc. Xem mục Liên kết phân hệ khác.

#### Phiếu công: Nút View Work Entries hiển thị những gì?
Cách hỏi khác: Xem danh sách công việc ở đâu?
Nút này mở cửa sổ xem danh sách công việc với các điều kiện lọc là thuộc về phiếu công hiện tại và thời gian thực hiện lớn hơn 0. Dữ liệu được nhóm theo Phòng ban và Nhân viên. Xem mục Nút bấm và chức năng.

#### Phiếu công: Khi tạo mới Phiếu công, hệ thống tự động điền những thông tin nào?
Cách hỏi khác: Các trường tự động điền khi tạo mới?
Hệ thống mặc định Trạng thái là Nháp và tự tính toán Công ty từ Nhân viên. Các trường Trạng thái, Công ty, Tên, Ngày bắt đầu, Ngày kết thúc, Hợp đồng, Công, Có xung đột, Giờ công, Ngày công tính lương, Số giờ phải làm, Số ngày phải làm, Số giờ công chuẩn, Số ngày công chuẩn đều được tự động điền khi lưu. Xem mục Giá trị tự động điền.

#### Phiếu công: Trường Công ty tự động lấy dữ liệu từ đâu?
Cách hỏi khác: Công ty lấy từ đâu; Trường Công ty tự điền
Trường Công ty mặc định tính lúc tạo mới và tự tính từ Nhân viên. Trường này có lưu giá trị. Xem mục Giá trị tự động điền.

#### Phiếu công: Ai có quyền thực hiện nút Regenerate Work Entries?
Cách hỏi khác: Ai được dùng nút tạo lại danh mục công việc?
Người dùng thuộc nhóm hr contract manager được quyền chạy nút này. Hệ thống yêu cầu Phiếu công phải ở trạng thái Nháp và có Hợp đồng để thực hiện. Xem mục nút bấm và chức năng Regenerate Work Entries.

#### Phiếu công: Khi nào có thể thực hiện hành động tạo lại bút toán công việc?
Cách hỏi khác: Làm sao để tạo lại bút toán công việc?
Người dùng có thể thực hiện hành động này khi Phiếu công đang ở trạng thái Nháp. Hệ thống sẽ kiểm tra điều kiện Hợp đồng phải có dữ liệu trước khi khởi tạo cửa sổ hỗ trợ. Xem mục Liên kết phân hệ khác.

#### Phiếu công: Các trường nào có thể sửa khi Phiếu công ở trạng thái Nháp?
Cách hỏi khác: Trạng thái Nháp sửa được những gì?
Người dùng có thể sửa được các trường Tên, Ngày bắt đầu, Ngày kết thúc và Nhân viên. Các trường khác như Tham chiếu, Công, Công ty và Bảng công sẽ bị khóa. Xem mục Sửa và xóa theo trạng thái.

#### Phiếu công: Hệ thống có gửi thông báo gì khi tạo Phiếu công không?
Cách hỏi khác: Có gửi email khi tạo phiếu công không?
Hệ thống gửi email xác nhận phiếu công và email nhắc nhở kiểm tra công hàng tuần đến địa chỉ email công việc của nhân viên. Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào hệ thống qua đường dẫn:
- Payroll ‣ Work Entries ‣ Work Logs
- Attendances ‣ Attendance Data ‣ Work Logs

Các danh mục cần khai báo trước:
- Nhân viên
- Công ty
- Bảng công

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã chốt -> Đã xác thực / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - |

### Các bước chính của chức năng

1. Cập nhật danh mục công việc: Người dùng sử dụng nút **Refresh Work Entries** khi Phiếu công ở trạng thái khác Nháp để cập nhật lại danh mục công việc.
2. Tạo lại danh mục công việc: Người dùng có quyền quản lý hợp đồng nhân sự sử dụng nút **Regenerate Work Entries** khi Phiếu công ở trạng thái khác Nháp hoặc không có Hợp đồng để tạo lại danh mục công việc. Hệ thống hiển thị thông báo xác nhận việc xóa toàn bộ danh mục công việc hiện tại trong giai đoạn được chọn và tạo lại mới.
3. Xem danh mục công việc: Người dùng sử dụng nút **View Work Entries** để xem danh mục công việc.

> **Lưu ý:** Việc thực hiện nút **Regenerate Work Entries** sẽ xóa toàn bộ danh mục công việc hiện có cho giai đoạn được chọn và tạo lại mới.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Phiếu công
1. Truy cập menu Work Logs.
2. Chọn tạo mới Phiếu công.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Trạng thái
   - Ngày bắt đầu
   - Ngày kết thúc
   - Nhân viên
   - Công ty
4. Nhấn lưu để tạo mới Phiếu công.

### Xem danh sách Phiếu công
1. Truy cập menu Work Logs.
2. Nhấn nút Xem danh sách Phiếu công để xem danh sách Phiếu công.

### Làm mới Phiếu công
1. Chọn Phiếu công có Trạng thái khác Nháp.
2. Nhấn nút Refresh Work Entries.

### Tạo lại Phiếu công
1. Chọn Phiếu công có Trạng thái khác Nháp hoặc không Hợp đồng.
2. Nhấn nút Regenerate Work Entries.
3. Xác nhận thông báo: This action will delete all existing work entries for the selected period and regenerate them. Are you sure you want to continue?
4. Hệ thống thực hiện xóa toàn bộ Phiếu công hiện tại cho giai đoạn được chọn và tạo lại.

## Kịch bản minh họa

Người dùng thực hiện quy trình tạo lại danh mục công việc khi Phiếu công đang ở trạng thái Nháp và có Hợp đồng.

1. Người dùng chọn Phiếu công cần xử lý.
2. Người dùng nhấn nút Regenerate Work Entries.
3. Hệ thống hiển thị cửa sổ chọn nhân viên và khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
4. Hệ thống tự động lấy dữ liệu từ trường Ngày bắt đầu và Ngày kết thúc của Phiếu công để làm mặc định.
5. Hệ thống thực thi quy trình tạo lại các bản ghi công việc với cấu hình bỏ qua kiểm tra xác thực.
6. Hệ thống xóa toàn bộ danh mục công việc hiện có cho giai đoạn được chọn và tạo lại mới.

> **Lưu ý:** Hệ thống sẽ hiển thị thông báo xác nhận việc xóa toàn bộ danh mục công việc hiện tại trong giai đoạn được chọn và tạo lại mới trước khi thực hiện.

### Kịch bản cập nhật danh mục công việc

Người dùng cập nhật lại danh mục công việc khi Phiếu công ở trạng thái khác Nháp.

1. Người dùng chọn Phiếu công cần cập nhật.
2. Người dùng nhấn nút Refresh Work Entries.
3. Hệ thống lọc các bản ghi có trạng thái là Nháp.
4. Hệ thống thực hiện tính toán lại nhật ký công việc với tùy chọn tạo bản ghi công việc là đúng.

### Kịch bản xem danh sách công việc

Người dùng xem danh sách công việc liên quan đến Phiếu công.

1. Người dùng nhấn nút Danh sách công việc trên Phiếu công.
2. Hệ thống mở cửa sổ xem danh sách công việc với các điều kiện lọc:
   - Thuộc về phiếu công hiện tại
   - Thời gian thực hiện lớn hơn 0
3. Hệ thống nhóm dữ liệu theo Phòng ban và Nhân viên.
4. Hệ thống thiết lập mặc định cho việc tạo mới, chỉnh sửa và xóa là không cho phép.
5. Hệ thống tự động lấy dữ liệu từ trường Ngày bắt đầu.

Số liệu minh họa:
- Ngày bắt đầu: 01/01/2024
- Ngày kết thúc: 31/01/2024
- Nhân viên: Nguyễn Văn A
- Phòng ban: Phòng Hành chính
- Các bút toán phát sinh được xác định dựa trên cấu hình của hệ thống [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (23 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên | Tùy chỉnh Xboss |
| Trạng thái | State | - | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | - | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | - | Tùy chỉnh Xboss |
| Là thời lượng sai | Is Wrong Duration | - | Tùy chỉnh Xboss |
| Nhân viên | Employee | - | Tùy chỉnh Xboss |
| Hợp đồng | Contract | - | Tùy chỉnh Xboss |
| Tham chiếu | Reference | - | Tùy chỉnh Xboss |
| Tính toán vào | Computed On | - | Tùy chỉnh Xboss |
| Công | Work Entry | - | Tùy chỉnh Xboss |
| Công | Work Entries Count | - | Tùy chỉnh Xboss |
| Có xung đột | Has Conflict | - | Tùy chỉnh Xboss |
| Giờ công | Duration | - | Tùy chỉnh Xboss |
| Ngày công tính lương | Duration Days | - | Tùy chỉnh Xboss |
| Số giờ phải làm | Duty Working Hours | - | Tùy chỉnh Xboss |
| Số ngày phải làm | Duty Working Days | - | Tùy chỉnh Xboss |
| Số giờ công chuẩn | Work Hours | - | Tùy chỉnh Xboss |
| Số ngày công chuẩn | Work Days | - | Tùy chỉnh Xboss |
| Công ty | Company | - | Tùy chỉnh Xboss |
| Bảng công | Batch | - | Tùy chỉnh Xboss |
| Số ngày phải làm thực tế | Actual Required Working Days | The actual number of required working days up to the current date. | Tùy chỉnh Xboss |
| Cảnh báo thiếu công | Missing Work Entries Warning | Warning message for missing work entries in this work log period. | Tùy chỉnh Xboss |
| Số ngày công còn thiếu | Missing Work Days | Missing work days in this work log period. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | tự tính từ Nhân viên, Ngày bắt đầu, Ngày kết thúc (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Trạng thái | Tự tính | mặc định Nháp; tự tính (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Ngày bắt đầu | Tự tính | tự tính (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Ngày kết thúc | Tự tính | tự tính từ Ngày bắt đầu (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Là thời lượng sai | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Hợp đồng | Tự tính | tự tính từ Nhân viên, Ngày bắt đầu, Ngày kết thúc (có lưu) | - | Luôn sửa được |
| Tham chiếu | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Tính toán vào | Người dùng nhập | - | - | Luôn sửa được |
| Công | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Nhân viên, Hợp đồng (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Công | Tự tính | tự tính từ Công | - | Luôn sửa được |
| Có xung đột | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Giờ công | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Ngày công tính lương | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số giờ phải làm | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Hợp đồng (có lưu) | - | Luôn sửa được |
| Số ngày phải làm | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Hợp đồng (có lưu) | - | Luôn sửa được |
| Số giờ công chuẩn | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Hợp đồng (có lưu) | - | Luôn sửa được |
| Số ngày công chuẩn | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Hợp đồng (có lưu) | - | Luôn sửa được |
| Công ty | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Nhân viên (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Bảng công | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Số ngày phải làm thực tế | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Hợp đồng | - | Luôn sửa được |
| Cảnh báo thiếu công | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Hợp đồng, Ngày bắt đầu | - | Luôn sửa được |
| Số ngày công còn thiếu | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Hợp đồng, Ngày bắt đầu | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang trong quá trình soạn thảo. |
| Đã chốt | - |
| Đã xác thực | Chứng từ đã được hệ thống hoặc người dùng xác thực. |
| Đã hủy | <tool_response/>{ |

## Giá trị tự động điền

Lúc tạo mới:
- Trạng thái: mặc định Nháp; tự tính (có lưu)
- Công ty: mặc định tính lúc tạo mới [Code]; tự tính từ Nhân viên (có lưu)

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Trạng thái, Công ty, Tên, Ngày bắt đầu, Ngày kết thúc, Hợp đồng, Công, Có xung đột, Giờ công, Ngày công tính lương, Số giờ phải làm, Số ngày phải làm, Số giờ công chuẩn, Số ngày công chuẩn

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Refresh Work Entries | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Regenerate Work Entries | ẩn khi Trạng thái khác Nháp hoặc không Hợp đồng | hr contract manager | Tùy chỉnh Xboss | có |
| action_open_work_entries | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Regenerate Work Entries
- Kích hoạt: nút Regenerate Work Entries trên Phiếu công
- Ai được chạy: hr contract manager. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái Nháp và có Hợp đồng. Thiếu thì hệ thống báo "This action will delete all existing work entries for the selected period and regenerate them. Are you sure you want to continue?"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái Phiếu công phải là Nháp và phải có Hợp đồng
  2. Hệ thống tạo cửa sổ chọn nhân viên và khoảng thời gian từ ngày bắt đầu đến ngày kết thúc
  3. Hệ thống thực thi quy trình tạo lại các bản ghi công việc với cấu hình bỏ qua kiểm tra xác thực
- Dữ liệu tự lấy: ngày bắt đầu lấy từ ngày bắt đầu; ngày kết thúc lấy từ ngày kết thúc
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Refresh Work Entries
- Kích hoạt: nút Refresh Work Entries trên Phiếu công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Nháp
- Các bước xử lý:
  1. Hệ thống lọc các bản ghi có trạng thái là Nháp.
  2. Hệ thống thực hiện tính toán lại nhật ký công việc với tùy chọn tạo bản ghi công việc là đúng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Danh sách công việc mở trên Phiếu công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ xem danh sách công việc với các điều kiện lọc:
     - Thuộc về phiếu công hiện tại
     - Thời gian thực hiện lớn hơn 0
  2. Hệ thống nhóm dữ liệu theo Phòng ban và Nhân viên
  3. Hệ thống thiết lập mặc định cho việc tạo mới, chỉnh sửa và xóa là không cho phép
- Dữ liệu tự lấy: ngày bắt đầu lấy từ trường ngày bắt đầu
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
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Nhân viên | "You've already requested a work log for %(employee_name)s from %(created_start)s to %(created_end)s which overlaps with this period: %(start)s - %(end)s" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Nháp | Đã chốt | Đã xác thực | Đã hủy |
| :--- | :--- | :--- | :--- | :--- |
| Tên | Sửa được | Khóa | Khóa | Khóa |
| Ngày bắt đầu | Sửa được | Khóa | Khóa | Khóa |
| Ngày kết thúc | Sửa được | Khóa | Khóa | Khóa |
| Nhân viên | Sửa được | Khóa | Khóa | Khóa |
| Tham chiếu | Sửa được | Khóa | Khóa | Khóa |
| Công | Khóa | Khóa | Khóa | Khóa |
| Công ty | Khóa | Khóa | Khóa | Khóa |
| Bảng công | Khóa | Khóa | Khóa | Khóa |

Chi tiết điều kiện:
*   Thêm mới: Người dùng có thể thêm mới Phiếu công ở bất kỳ trạng thái nào.
*   Xóa: Chưa xác định [?].

> **Lưu ý:** Các trường Công, Công ty và Bảng công luôn bị khóa trên một số màn hình.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Cron
Không có.

Hành động tự động
Không có.

Email
Hệ thống gửi email dựa trên các mẫu sau:
*   Biểu mẫu - Gửi email xác nhận phiếu công: Gửi đến địa chỉ email công việc của nhân viên.
*   Biểu mẫu - Gửi email nhắc nhở kiểm tra công hàng tuần: Gửi đến địa chỉ email công việc của nhân viên.

Việc cần làm
Không có.

Theo dõi trên chứng từ
Hệ thống ghi lại lịch sử thay đổi cho các trường sau:
*   Trạng thái
*   Ngày bắt đầu
*   Ngày kết thúc
*   Hợp đồng
*   Bảng công

## Liên kết phân hệ khác

Khi thực hiện các thao tác trên Phiếu công, hệ thống hỗ trợ liên kết với các phân hệ khác thông qua chức năng tạo lại bút toán công việc.

### Liên kết phân hệ khác

Khi Phiếu công ở trạng thái Nháp, người dùng có thể thực hiện hành động tạo lại bút toán công việc. Hệ thống sẽ kiểm tra điều kiện Hợp đồng phải có dữ liệu. Nếu thỏa mãn, hệ thống khởi tạo cửa sổ hỗ trợ để thực hiện việc tính toán và tạo lại các bút toán công việc dựa trên khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.

> **Lưu ý:** Hệ thống chỉ cho phép thực hiện hành động này khi **Phiếu công** đang ở trạng thái **Nháp**.

Các bút toán phát sinh được xác định dựa trên cấu hình của hệ thống. [?]

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer: Manage all employees | có | có | có | có |
| Administrator | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự có quyền đọc, ghi, tạo và xóa nhật ký chấm công. Người dùng cơ bản chỉ có quyền đọc nhật ký chấm công.

Quy tắc lọc bản ghi áp dụng cho mọi người: chỉ thấy dữ liệu thuộc công ty đang chọn. Quy tắc nhóm áp dụng cho người dùng cơ bản: chỉ thấy bản ghi thuộc quyền quản lý của chính họ hoặc cấp trên trực tiếp. Các quy tắc này được gộp theo cơ chế: quy tắc toàn cục phải thỏa mãn đồng thời, quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống hỗ trợ đa công ty với trường công ty trên mẫu dữ liệu và quy tắc lọc theo công ty. Các nút như Regenerate Work Entries bị ẩn đối với nhóm người dùng cơ bản. Hệ thống có chức năng vượt phân quyền để thực hiện các tác vụ quản trị.

Vai trò quản trị viên có quyền thực hiện mọi thao tác trên nhật ký chấm công. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-018 | Trường Ngày tính toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị cho người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_work_entry_log.md#trường) | Giữ nguyên vì đây là trường tính toán nội bộ. |
| HT-H-019 | Trường Giờ làm việc trực nhật không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_work_entry_log.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_work_entry_log.md](../../_tech/HCM/hr_work_entry_log.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
