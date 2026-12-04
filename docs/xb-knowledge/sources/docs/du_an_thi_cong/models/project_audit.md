---
title: Kế hoạch Audit
linh_vuc: Dự án & Thi công
loai: chung_tu
model: project.audit.plan
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Kế hoạch Audit

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch Audit là chứng từ dùng để lập kế hoạch kiểm toán dự án.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp, Đã nộp, Đã duyệt, Từ chối, Hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Execute Audit, Open Audit, Tạo mới
- [Chặn chính](#quy-tắc-chặn): Ngày kết thúc trước ngày bắt đầu, Ngày bắt đầu trong quá khứ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Kiểm toán dự án

## Hỏi đáp nhanh

#### Kế hoạch Audit: Nhấn nút Execute Audit thì hệ thống làm gì?
Cách hỏi khác: Nút Execute Audit có tác dụng gì; Khi bấm Execute Audit hệ thống xử lý thế nào
Hệ thống kiểm tra xem đã có bản ghi thực thi nào liên quan đến Kế hoạch Audit này chưa. Nếu đã tồn tại, hệ thống mở bản ghi đó; nếu chưa có, hệ thống tạo mới bản ghi thực thi dựa trên dữ liệu từ Kế hoạch Audit và mở giao diện biểu mẫu mới. Kết quả là sinh chứng từ ở trạng thái Nháp và bút toán Nợ/Có theo trường cấu hình. Xem mục Nút bấm và chức năng.

#### Kế hoạch Audit: Tại sao không thể lưu ngày bắt đầu trong quá khứ?
Cách hỏi khác: Lỗi ngày bắt đầu là gì; Tại sao hệ thống báo lỗi ngày bắt đầu
Hệ thống kiểm tra và không cho phép ngày bắt đầu là ngày trong quá khứ. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Audit: Tại sao không thể lưu ngày kết thúc trước ngày bắt đầu?
Cách hỏi khác: Lỗi ngày kết thúc là gì; Tại sao không lưu được ngày kết thúc
Hệ thống kiểm tra điều kiện ngày tháng khi lưu thay đổi và không cho phép ngày kết thúc trước ngày bắt đầu. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Audit: Làm thế nào để chuyển sang trạng thái Đã duyệt?
Cách hỏi khác: Cách để duyệt kế hoạch; Làm sao để chuyển sang Đã duyệt
Nhấn nút Open Audit để chuyển từ trạng thái Đã nộp sang Đã duyệt. Xem mục Quy trình.

#### Kế hoạch Audit: Tại sao không thể chỉnh sửa các trường khi ở trạng thái Đã duyệt?
Cách hỏi khác: Tại sao bị khóa khi đã duyệt; Tại sao không sửa được dữ liệu khi đã duyệt
Các trường như Dự án, Phòng ban, Đánh Giá Viên, Đại diện BCH, Ngày bắt đầu, Ngày kết thúc, Loại kiểm toán, Tài liệu đính kèm và Ghi chú sẽ bị khóa khi ở trạng thái Đã duyệt. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Audit: Làm thế nào để sửa dữ liệu khi hệ thống không cho phép xóa?
Cách hỏi khác: Làm sao sửa khi không xóa được; Cách xử lý khi không xóa được chứng từ
Người dùng có thể thêm mới hoặc chỉnh sửa dữ liệu khi chứng từ ở trạng thái Nháp. Hệ thống không cho phép xóa chứng từ ở bất kỳ trạng thái nào [?]. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch Audit: Hệ thống tự động điền những trường nào khi tạo mới?
Cách hỏi khác: Trường nào tự động điền?; Tạo mới tự điền gì?
Hệ thống tự động điền các trường Tham khảo, Đánh Giá Viên, Công ty, Loại kiểm toán và Trạng thái khi tạo mới. Tham khảo và Đánh Giá Viên được tính toán mặc định lúc tạo mới và gán thêm khi lưu. Xem mục Giá trị tự động điền.

#### Kế hoạch Audit: Khi thay đổi Dự án thì hệ thống làm gì?
Cách hỏi khác: Đổi dự án thì sao?; Thay đổi dự án tự điền gì?
Khi đổi Dự án, hệ thống tự động điền trường Đại diện BCH. Xem mục Giá trị tự động điền.

#### Kế hoạch Audit: Ai có quyền xem và chỉnh sửa kế hoạch Audit?
Cách hỏi khác: Phân quyền cho ai?; Ai được quyền sửa?
Người dùng thuộc nhóm Quản lý dự án có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng dự án có quyền xem, tạo, chỉnh sửa nhưng không được xóa bản ghi. Xem mục Phân quyền.

#### Kế hoạch Audit: Hệ thống có tạo ra chứng từ nào khác khi tạo kế hoạch không?
Cách hỏi khác: Có liên kết với phân hệ nào không?; Tạo kế hoạch có tạo chứng từ khác không?
Khi tạo Kế hoạch Audit, hệ thống tự động tạo chứng từ Kiểm toán dự án. Chưa xác định các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương từ hành động này. Xem mục Liên kết phân hệ khác.

#### Kế hoạch Audit: Làm thế nào để chuyển kế hoạch sang trạng thái Đã nộp?
Cách hỏi khác: Cách chuyển sang Đã nộp?; Nút nào để nộp?
Nhấn nút Execute Audit để chuyển sang trạng thái Đã nộp. Xem mục Quy trình.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập menu Audit Plans để thực hiện các thiết lập ban đầu.

Các danh mục cần khai báo trước khi sử dụng:
* Dự án
* Phòng ban
* Phòng Ban Đánh Giá
* Loại dự án
* Loại kiểm toán
* Trạng thái
* Công ty

Hệ thống tự động cấp số chứng từ theo định dạng AP và độ dài 5 ký tự.

Không có tham số cần bật.

## Quy trình

Nháp -> Đã nộp -> Đã duyệt / Từ chối / Hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã nộp | Execute Audit | - | - |
| Đã nộp | Đã duyệt | Open Audit | - | - |
| Đã nộp | Từ chối | - | - | - |
| Đã nộp | Hủy | - | - | - |

Các bước chính của chức năng:
1. Tạo kế hoạch Audit ở trạng thái Nháp.
2. Nhấn nút Execute Audit để chuyển sang trạng thái Đã nộp.
3. Nhấn nút Open Audit để chuyển sang trạng thái Đã duyệt.
4. Hệ thống cho phép chuyển sang trạng thái Từ chối hoặc Hủy từ trạng thái Đã nộp. Các điều kiện và quyền hạn cho các trạng thái này chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Kế hoạch Audit
1. Truy cập menu Audit Plans.
2. Chọn tạo mới Kế hoạch Audit.
3. Nhập các thông tin bắt buộc:
   - Tham khảo
   - Dự án
   - Đánh Giá Viên
   - Ngày bắt đầu
4. Nhấn Execute Audit.
Kết quả: Hệ thống tạo mới bản ghi Kế hoạch Audit với số hiệu bắt đầu bằng AP và có 5 chữ số tiếp theo.

### Mở Kế hoạch Audit
1. Truy cập menu Audit Plans.
2. Chọn Kế hoạch Audit cần xem.
3. Nhấn Open Audit.
Kết quả: Hệ thống hiển thị nội dung Kế hoạch Audit.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản lập và thực thi kế hoạch Audit

Kế hoạch Audit được khởi tạo ở trạng thái Nháp. Người dùng nhập các thông tin cần thiết và nhấn nút Execute Audit.

Hệ thống kiểm tra sự tồn tại của bản ghi thực thi liên quan đến Kế hoạch Audit này. Nếu chưa có bản ghi thực thi, hệ thống tạo mới bản ghi thực thi dựa trên dữ liệu chuẩn bị từ Kế hoạch Audit và mở giao diện biểu mẫu của bản ghi thực thi mới tạo.

Hành động này sinh ra chứng từ Kiểm toán dự án ở trạng thái Nháp. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Tên: New
- Trạng thái: Nháp
- Kết quả: Hệ thống lấy số tiếp theo từ chuỗi số kế tiếp của Kế hoạch Audit để đặt tên và sinh Kế hoạch Audit ở trạng thái Nháp.

### Kịch bản phê duyệt kế hoạch Audit

Kế hoạch Audit đang ở trạng thái Đã nộp. Người dùng nhấn nút Open Audit để chuyển sang trạng thái Đã duyệt.

Hệ thống mở cửa sổ hành động với điều kiện lọc theo ID của Kế hoạch Audit hiện tại.

> **Lưu ý:** Các điều kiện và quyền hạn cho trạng thái Từ chối hoặc Hủy từ trạng thái Đã nộp chưa xác định [?].

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương từ hành động tạo chứng từ Kiểm toán dự án.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (24 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trạng thái | Status | - | Tùy chỉnh Xboss |
| Tham khảo | Reference | - | Tùy chỉnh Xboss |
| Dự án | Project | - | Tùy chỉnh Xboss |
| Phòng ban | Department | - | Tùy chỉnh Xboss |
| Phòng ban | Departments | - | Tùy chỉnh Xboss |
| Phòng Ban Đánh Giá | Evaluation Department | - | Tùy chỉnh Xboss |
| Đánh Giá Viên | Auditor | - | Tùy chỉnh Xboss |
| Đại diện BCH | BOD Representative | - | Tùy chỉnh Xboss |
| Bod Representative Ids Domain | Bod Representative Ids Domain | - | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | - | Tùy chỉnh Xboss |
| Ngày kết thúc | End Date | - | Tùy chỉnh Xboss |
| Ngày bắt đầu thực tế | Audit Start Date | - | Tùy chỉnh Xboss |
| Ngày kết thúc thực tế | Audit End Date | - | Tùy chỉnh Xboss |
| Loại dự án | Project Category | - | Tùy chỉnh Xboss |
| Loại kiểm toán | Audit Type | - | Tùy chỉnh Xboss |
| Trạng thái | Status | - | Tùy chỉnh Xboss |
| Thực hiện Audit | Audits | - | Tùy chỉnh Xboss |
| Tài liệu đính kèm | Document Attachments | - | Tùy chỉnh Xboss |
| Ghi chú | Note | - | Tùy chỉnh Xboss |
| Công ty | Company | - | Tùy chỉnh Xboss |
| Tiến độ | Progress | - | Tùy chỉnh Xboss |
| Màu tiến độ | Progress Color | - | Tùy chỉnh Xboss |
| Đã gửi nhắc nhở sắp tới | Upcoming Reminder Sent | - | Tùy chỉnh Xboss |
| Đã gửi nhắc nhở quá hạn | Overdue Reminder Sent | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trạng thái | Tự tính | tự tính từ Trạng thái (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tham khảo | Hệ thống điền | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Dự án | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái là Đã duyệt |
| Phòng ban | Người dùng nhập | - | - | Luôn sửa được |
| Phòng ban | Tự tính | tự tính từ Đánh Giá Viên (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Phòng Ban Đánh Giá | Người dùng nhập | - | - | Luôn sửa được |
| Đánh Giá Viên | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái là Đã duyệt |
| Đại diện BCH | Người dùng nhập | điền khi đổi Dự án | - | Khóa khi Trạng thái là Đã duyệt |
| Bod Representative Ids Domain | Tự tính | tự tính | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái là Đã duyệt |
| Ngày kết thúc | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã duyệt |
| Ngày bắt đầu thực tế | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Ngày kết thúc thực tế | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Loại dự án | Tự lấy | lấy từ Dự án | - | Không sửa tay (tự tính hoặc tự lấy) |
| Loại kiểm toán | Người dùng nhập | tự điền lúc tạo mới | - | Khóa khi Trạng thái là Đã duyệt |
| Trạng thái | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |
| Thực hiện Audit | Người dùng nhập | - | - | Luôn sửa được |
| Tài liệu đính kèm | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã duyệt |
| Ghi chú | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã duyệt |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tiến độ | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Ngày kết thúc thực tế | - | Không sửa tay (tự tính hoặc tự lấy) |
| Màu tiến độ | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc, Ngày kết thúc thực tế | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đã gửi nhắc nhở sắp tới | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Đã gửi nhắc nhở quá hạn | Người dùng nhập | mặc định False | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang trong quá trình soạn thảo |
| Đã nộp | - |
| Đã duyệt | Chứng từ đã được phê duyệt |
| Từ chối | Chứngor bị từ chối |
| Hủy | Chứng từ đã bị hủy |

Giá trị của Tiến độ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chậm tiến độ | - |
| Chưa đến hạn | - |
| Đang thực hiện | - |
| Hoàn thành | - |

## Giá trị tự động điền

Lúc tạo mới:
- Tham khảo: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới
- Đánh Giá Viên: mặc định tính lúc tạo mới [Code]
- Công ty: mặc định tính lúc tạo mới [Code]
- Đã gửi nhắc nhở sắp tới: mặc định False
- Đã gửi nhắc nhở quá hạn: mặc định False
- Loại kiểm toán: tự điền lúc tạo mới
- Trạng thái: tự điền lúc tạo mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Dự án: hệ thống điền Đại diện BCH

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tham khảo (gán thêm khi lưu mới), Trạng thái, Phòng ban, Ngày bắt đầu thực tế, Ngày kết thúc thực tế

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Execute Audit | luôn hiện | - | Tùy chỉnh Xboss | có |
| Open Audit | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Open Audit
- Kích hoạt: nút Open Audit trên Kế hoạch Audit
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hành động với điều kiện lọc theo ID của Kế hoạch Audit hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Execute Audit
- Kích hoạt: nút Execute Audit trên Kế hoạch Audit
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra xem đã có bản ghi thực thi nào liên quan đến Kế hoạch Audit này chưa.
  2. Nếu đã tồn tại bản ghi thực thi, hệ thống mở bản ghi đó.
  3. Nếu chưa có bản ghi thực thi, hệ thống tạo mới bản ghi thực thi dựa trên dữ liệu chuẩn bị từ Kế hoạch Audit.
  4. Hệ thống mở giao diện biểu mẫu của bản ghi thực thi mới tạo.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh chứng từ ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu tên là "New" thì lấy số tiếp theo từ chuỗi số kế tiếp của Kế hoạch Audit
- Dữ liệu tự lấy: tên lấy từ chuỗi số kế tiếp của Kế hoạch Audit
- Kết quả: tên đổi giá trị; sinh Kế hoạch Audit ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc | "End date cannot be before start date." | [?] |
| Lưu thay đổi Ngày bắt đầu, Công ty | "f"{_('Invalid Start Date')}\n\n{plan._start_date_not_past_message()}"" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

Bảng quy định quyền chỉnh sửa các trường dựa trên trạng thái của Kế hoạch Audit:

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Trạng thái | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tham khảo | - | Không sửa tay |
| Dự án | Đã duyệt | Khóa |
| Phòng ban | Một số màn hình | Khóa |
| Đánh Giá Viên | Đã duyệt | Khóa |
| Đại diện BCH | Đã duyệt | Khóa |
| Ngày bắt đầu | Đã duyệt | Khóa |
| Ngày kết thúc | Đã duyệt | Khóa |
| Loại dự án | - | Không sửa tay (tự tính hoặc tự lấy) |
| Loại kiểm toán | Đã duyệt | Khóa |
| Tài liệu đính kèm | Đã duyệt | Khóa |
| Ghi chú | Đã duyệt | Khóa |
| Công ty | Một số màn hình | Khóa |
| Tiến độ | - | Không sửa tay (tự tính hoặc tự lấy) |
| Màu tiến độ | - | Không sửa tay (tự tính hoặc tự lấy) |

Thêm và xóa dữ liệu

Người dùng có thể thêm mới hoặc chỉnh sửa dữ liệu khi chứng từ ở trạng thái Nháp.

Hệ thống không cho phép xóa chứng từ ở bất kỳ trạng thái nào [?].

> **Lưu ý:** Hệ thống kiểm tra điều kiện ngày tháng khi lưu thay đổi. Ngày kết thúc không được trước ngày bắt đầu. Ngày bắt đầu không được là ngày trong quá khứ.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống chạy tác vụ Project Audit: Plan upcoming / overdue reminders với tần suất 1 ngày một lần. Việc kích hoạt tác vụ này được thiết lập theo cấu hình khi cài [?].

Hệ thống thực hiện các hành động sau:
- Tạo hoạt động lịch trình (activity_schedule) cho các bản ghi Kế hoạch Audit.
- Theo dõi các thay đổi trên các trường: Trạng thái, Dự án, Phòng ban, Phòng Ban Đánh Giá, Đánh Giá Viên, Đại diện BCH, Ngày bắt đầu, Ngày kết thúc, Loại kiểm toán.

Các thông tin về việc gửi email và các việc cần làm cụ thể chưa xác định [?].

> **Lưu ý:** Hệ thống chưa có quy định xử lý khi xảy ra lỗi trong quá trình chạy tự động.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi tạo Kế hoạch Audit, hệ thống tự động tạo chứng từ Kiểm toán dự án.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương từ hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý dự án có quyền xem, tạo, chỉnh sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng dự án có quyền xem, tạo, chỉnh sửa nhưng không được xóa bản ghi.

Quy tắc lọc bản ghi áp dụng cho mọi người yêu cầu thỏa mãn đồng thời các điều kiện của quy tắc toàn cục. Quy tắc nhóm chỉ yêu cầu thỏa mãn một trong các điều kiện của nhóm đó. Bản ghi có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn.

Người dùng thuộc nhóm Người dùng dự án chỉ thấy bản ghi nếu là người tạo, là kiểm toán viên, là đại diện ban điều hành hoặc là người dùng của dự án. Người dùng thuộc nhóm Người dùng dự án có quyền xem bản ghi nếu là thành viên của dự án.

Các trường và nút chức năng được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống thực hiện chức năng tạo bản ghi kiểm toán bằng cách vượt phân quyền.

Vai trò Quản lý dự án có quyền quản trị đầy đủ trên bản ghi. Vai trò Người dùng dự án có quyền hạn bị giới hạn bởi các điều kiện lọc cụ thể. [?]

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Thực hiện Audit | Danh sách dòng con của chứng từ | Kiểm toán dự án |
| Tài liệu đính kèm | Danh sách dòng con của chứng từ | Tài liệu kế hoạch kiểm toán đính kèm |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-014 | Hệ thống sử dụng tham chiếu cứng qua XML ID để lấy danh sách các giai đoạn của kế hoạch kiểm toán. Việc sử dụng XML ID giúp hệ thống tự động liên kết bản ghi với các giai đoạn được định nghĩa sẵn trong cấu hình. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cách xử lý logic nội bộ để duy trì tính toàn vẹn của dữ liệu. |
| HT-DA-015 | Hệ thống sử dụng quyền hệ thống để tìm kiếm bản ghi hiện có trong kế hoạch kiểm toán nhằm đảm bảo không bị giới hạn bởi quy tắc truy cập dữ liệu. | Việc sử dụng quyền hệ thống ở đây là cần thiết để kiểm tra sự tồn thị của bản ghi trước khi tạo mới, tránh việc bỏ sót dữ liệu do quy tắc truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-DA-016 | Hệ thống sử dụng quyền hệ thống để tìm kiếm bản ghi trong kế hoạch kiểm toán, loại bỏ giới hạn truy cập dữ liệu. | Việc sử dụng quyền hệ thống cho phép kiểm tra sự tồn tại của bản ghi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kỹ thực xử lý quy tắc truy cập dữ liệu. |
| HT-DA-017 | Trường Bộ phận không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#trường) | Giữ nguyên. |
| HT-DA-018 | Trường Bộ phận đánh giá hiện không có trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý ngầm hoặc trên các view khác chưa được quét. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/project_audit_plan.md](../../_tech/du_an_thi_cong/project_audit_plan.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
