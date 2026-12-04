---
title: Nguồn lực thời gian làm việc
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: resource.calendar
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Nguồn lực thời gian làm việc

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Lịch làm việc của nguồn lực
- [Ai thao tác](#phân-quyền): Người dùng và Quản lý hợp đồng nhân sự
- [Quy trình](#quy-trình): Xem lịch làm việc và chuyển đổi chế độ hiển thị giữa 1 tuần và 2 tuần
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Switch to 2 weeks calendar và Mở hợp đồng
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Thời gian làm việc khi không đúng quy định
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Nguồn lực thời gian làm việc

## Hỏi đáp nhanh

#### Nguồn lực thời gian làm việc: Khi nào hệ thống hiển thị cảnh báo xác nhận khi chuyển đổi chế độ lịch?
Cách hỏi khác: Tại sao có thông báo xác nhận khi đổi lịch?; Cảnh báo hiện ra khi nào?
Hệ thống hiển thị cảnh báo xác nhận khi người dùng chuyển đổi chế độ lịch vì toàn bộ dữ liệu nhập liệu sẽ bị mất. Xem mục Quy trình.

#### Nguồn lực thời gian làm việc: Tại sao không lưu được thay đổi Thời gian làm việc?
Cách hỏi khác: Lỗi lưu Thời gian làm việc báo gì?; Tại sao không lưu được?
Hệ thống báo "In a calendar with 2 weeks mode, all periods need to be in the sections." khi lưu thay đổi Thời gian làm việc. Xem mục Quy tắc chặn.

#### Nguồn lực thời gian làm việc: Nút Switch to 1 week calendar có tác dụng gì?
Cách hỏi khác: Bấm nút chuyển sang lịch 1 tuần để làm gì?; Chức năng của nút Switch to 1 week calendar là gì?
Hệ thống cập nhật trường Lịch ở chế độ 1 tuần và Thời gian làm việc. Hệ thống xóa các bản ghi hiện tại của Thời gian làm việc và lấy dữ liệu mặc định để gán lại. Xem mục Nút bấm và chức năng.

#### Nguồn lực thời gian làm việc: Làm thế nào để xem hợp đồng của nguồn lực?
Cách hỏi khác: Xem hợp đồng ở đâu?; Cách xem thông tin hợp đồng?
Người dùng chọn nút Xem hợp đồng để xem hợp đồng. Lưu ý rằng chức năng này yêu cầu quyền quản lý hợp đồng nhân sự. Xem mục Xem lịch nghỉ phép và hợp đồng.

#### Nguồn lực thời gian làm việc: Làm thế nào để xem lịch nghỉ phép của nguồn lực?
Cách hỏi khác: Xem lịch nghỉ phép của nhân viên ở đâu?; Cách xem lịch nghỉ phép?
Người dùng chọn nút Xem lịch nghỉ phép của nguồn lực để xem lịch nghỉ phép của nguồn lực. Xem mục Xem lịch nghỉ phép và hợp đồng.

#### Nguồn lực thời gian làm việc: Làm thế nào để chuyển đổi lịch làm việc sang chế độ 1 tuần?
Cách hỏi khác: Chuyển về lịch 1 tuần như thế nào?; Cách đổi lịch 1 tuần
Chọn nút Switch to 1 week calendar và xác nhận thông báo hệ thống. Hệ thống sẽ cập nhật trường Lịch ở chế độ 1 tuần và Thời gian làm việc. Lưu ý rằng toàn bộ dữ liệu nhập liệu hiện tại sẽ bị mất sau khi chuyển đổi. Xem mục Chuyển đổi lịch làm việc 1 tuần.

#### Nguồn lực thời gian làm việc: Ai có quyền xem hợp đồng của nguồn lực?
Cách hỏi khác: Ai được xem hợp đồng?; Quyền xem hợp đồng
Quản lý hợp đồng nhân sự có quyền xem hợp đồng. Xem mục Xem lịch nghỉ phép và hợp đồng.

#### Nguồn lực thời gian làm việc: Hệ thống tự động điền những trường nào khi tạo mới?
Cách hỏi khác: Trường nào tự động điền?; Tạo mới tự điền gì
Các trường Đang hoạt động, Công ty, Múi giờ, Thời gian làm việc và Tên sẽ tự điền lúc tạo mới. Trường Thời gian làm việc tự tính từ Công ty. Xem mục Giá trị tự động điền.

#### Nguồn lực thời gian làm việc: Việc thực hiện hành động trên nguồn lực thời gian làm việc có ảnh hưởng đến các phân hệ khác không?
Cách hỏi khác: Có liên kết với phân hệ nào không?; Ảnh hưởng đến kho hay kế toán không
Hệ thống thực hiện chuyển đổi dữ liệu sang Chi tiết ngày nghỉ của tài nguyên. Hiện tại chưa xác định dữ liệu về việc phát sinh bút toán sang kế toán, phiếu kho, dự án hoặc lương khi thực hiện hành động này. Xem mục Liên kết phân hệ khác.

#### Nguồn lực thời gian làm việc: Các trường nào tự động cập nhật khi lưu chứng từ?
Cách hỏi khác: Lưu thì trường nào tự tính?; Cập nhật khi lưu
Các trường Thời gian làm việc, Thời gian nghỉ chung và Giờ trung bình mỗi ngày sẽ tự động cập nhật khi lưu. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Settings ‣ Technical ‣ Resource ‣ Working Schedules.

Người dùng cần khai báo các danh mục sau:
*   Công ty
*   Tên
*   Múi giờ

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Xem lịch làm việc của nguồn lực.
2. Chuyển đổi chế độ hiển thị lịch giữa 1 tuần và 2 tuần.
3. Xem các thông tin liên quan đến hợp đồng và các loại nghỉ phép.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | Lịch ở chế độ 2 tuần | Switch to 2 weeks calendar | - | Khi không ở chế độ Lịch ở chế độ 2 tuần |
| - | Lịch ở chế độ 1 tuần | Switch to 1 week calendar | - | Khi đang ở chế độ Lịch ở chế độ 2 tuần |
| - | - | Xem loại nghỉ phép | - | Luôn |
| - | - | Xem lịch nghỉ phép | Không ai | Luôn |
| - | - | Xem nguồn lực | Người dùng | Luôn |
| - | - | Xem hợp đồng | Quản lý hợp đồng nhân sự | Luôn |

> **Lưu ý:** Khi chuyển đổi chế độ lịch, hệ thống hiển thị cảnh báo xác nhận vì toàn bộ dữ liệu nhập liệu sẽ bị mất.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Chuyển đổi lịch làm việc 2 tuần
1. Chọn nút Switch to 2 weeks calendar.
2. Xác nhận thông báo hệ thống để chuyển đổi lịch.
3. Hệ thống cập nhật trường Lịch ở chế độ 2 tuần và Thời gian làm việc.

> **Lưu ý:** Tất cả các mục nhập liệu hiện tại sẽ bị mất sau khi chuyển đổi.

### Chuyển đổi lịch làm việc 1 tuần
1. Chọn nút Switch to 1 week calendar.
2. Xác nhận thông báo hệ thống để chuyển đổi lịch.
3. Hệ thống cập nhật trường Lịch ở chế độ 1 tuần và Thời gian làm việc.

> **Lưu ý:** Tất cả các mục nhập liệu hiện tại sẽ bị mất sau khi chuyển đổi.

### Xem lịch nghỉ phép và hợp đồng
1. Chọn nút Xem lịch nghỉ phép chung để xem lịch nghỉ phép chung.
2. Chọn nút Xem lịch nghỉ phép của nguồn lực để xem lịch nghỉ phép của nguồn lực.
3. Chọn nút Xem thông tin nguồn lực để xem thông tin nguồn lực.
4. Chọn nút Xem hợp đồng để xem hợp đồng (yêu cầu quyền quản lý hợp đồng nhân sự).

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản chuyển đổi chế độ hiển thị lịch 2 tuần

Kịch bản này mô tả việc thay đổi chế độ hiển thị từ 1 tuần sang 2 tuần trên Nguồn lực thời gian làm việc.

1. Người dùng đang ở chế độ Lịch ở chế độ 1 tuần.
2. Người dùng nhấn nút Switch to 2 weeks calendar.
3. Hệ thống hiển thị thông báo xác nhận: Are you sure you want to switch this calendar to 2 weeks calendar? All entries will be lost.
4. Người dùng xác nhận thực hiện.
5. Hệ thống xóa các bản ghi hiện tại của Thời gian làm việc.
6. Hệ thống tạo mới các bản ghi mặc định cho tuần thứ nhất và tuần thứ hai.
7. Hệ thống cập nhật trường Lịch ở chế độ 2 tuần thành True.
8. Hệ thống lấy dữ liệu mặc định cho Thời gian làm việc.
9. Hệ thống cập nhật tuần thứ nhất với loại tuần 0 và thứ tự 1.
10. Hệ thống cập nhật tuần thứ hai với loại tuần 1 và thứ tự 26.
11. Hệ thống cập nhật lại dữ liệu Thời gian làm việc.
12. Hệ thống cập nhật tuần thứ nhất với loại tuần 0 và thứ tự 1.
13. Hệ thống cập nhật tuần thứ hai với loại tuần 1 và thứ tự 26.
14. Hệ thống cập nhật lại dữ liệu Thời gian làm việc.

Kết quả:
- Trường Lịch ở chế độ 2 tuần thay đổi giá trị.
- Dữ liệu Thời gian làm việc thay đổi giá trị.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Nút Switch to 2 weeks calendar chỉ hiển thị khi Lịch ở chế độ 2 tuần.

### Kịch bản xem danh sách hợp đồng

Kịch bản này mô tả việc xem các hợp đồng liên quan đến nguồn lực.

1. Quản lý hợp đồng nhân sự truy cập vào Nguồn lực thời gian làm việc.
2. Người dùng nhấn nút Mở hợp đồng.
3. Hệ thống mở giao diện danh sách hợp đồng với bộ lọc theo lịch làm việc và nhân viên có dữ liệu.

Kết quả:
- Hệ thống hiển thị danh sách hợp đồng liên quan.
- Các thông tin khác chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (15 trường); 2 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên | Chuẩn Odoo |
| Đang hoạt động | Active | Đang hoạt động | Chuẩn Odoo |
| Công ty | Company | Công ty | Chuẩn Odoo |
| Thời gian làm việc | Working Time | Thời gian làm việc | Chuẩn Odoo |
| Giờ trung bình mỗi ngày | Average Hour per Day | Average hours per day a resource is supposed to work with this calendar. | Chuẩn Odoo |
| Múi giờ | Timezone | Múi giờ | Chuẩn Odoo |
| Múi giờ chênh lệch | Timezone offset | Múi giờ chênh lệch | Chuẩn Odoo |
| Lịch ở chế độ 2 tuần | Calendar in 2 weeks mode | Lịch ở chế độ 2 tuần | Chuẩn Odoo |
| Giải trình | Explanation | Giải trình | Chuẩn Odoo |
| # Hợp đồng đang sử dụng | # Contracts using it | # Hợp đồng đang sử dụng | Chuẩn Odoo |
| Số đơn nghỉ phép | Time Off Count | Số đơn nghỉ phép | Chuẩn Odoo |
| Ghi chú | Notes | Ghi chú | Tùy chỉnh Xboss |
| Lịch làm việc theo ca | Is Planning Calendar | Lịch làm việc theo quan ca | Tùy chỉnh Xboss |
| Số giờ tính nửa ngày công | Hour To Have Half Work Day | Số giờ tính nửa ngày công | Tùy chỉnh Xboss |
| Số giờ tính một ngày công | Hour To Have One Work Day | Số giờ tính một ngày công | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Thời gian làm việc | Tự tính | tự điền lúc tạo mới; tự tính từ Công ty (có lưu) | - | Luôn sửa được |
| Giờ trung bình mỗi ngày | Tự tính | tự tính từ Thời gian làm việc, Lịch ở chế độ 2 tuần (có lưu) | - | Luôn sửa được |
| Múi giờ | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Múi giờ chênh lệch | Tự tính | tự tính từ Múi giờ | - | Luôn sửa được |
| Lịch ở chế độ 2 tuần | Người dùng nhập | - | - | Luôn sửa được |
| Giải trình | Tự tính | tự tính từ Lịch ở chế độ 2 tuần | - | Luôn sửa được |
| # Hợp đồng đang sử dụng | Tự tính | tự tính | - | Luôn sửa được |
| Số đơn nghỉ phép | Tự tính | tự tính | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| Lịch làm việc theo ca | Người dùng nhập | - | - | Luôn sửa được |
| Số giờ tính nửa ngày công | Người dùng nhập | - | - | Luôn sửa được |
| Số giờ tính một ngày công | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]
- Múi giờ: mặc định tính lúc tạo mới [Code]
- Thời gian làm việc: tự điền lúc tạo mới; tự tính từ Công ty (có lưu)
- Tên: tự điền lúc tạo mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Thời gian làm việc, Thời gian nghỉ chung, Giờ trung bình mỗi ngày

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Switch to 2 weeks calendar | ẩn khi Lịch ở chế độ 2 tuần | - | Chuẩn Odoo | có |
| Switch to 1 week calendar | ẩn khi không Lịch ở chế độ 2 tuần | - | Chuẩn Odoo | có |
| %(resource_calendar_leaves_action_from_calendar)d | luôn hiện | no one | - | có |
| %(resource_resource_action_from_calendar)d | luôn hiện | user | - | có |
| action_open_contracts | luôn hiện | hr contract manager | Chuẩn Odoo | có |
| %(resource_calendar_global_leaves_action_from_calendar)d | luôn hiện | - | - | có |

#### Switch to 2 weeks calendar
- Kích hoạt: nút Switch to 2 weeks calendar trên Nguồn lực thời gian làm việc
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống hiển thị thông báo xác nhận: Are you sure you want to switch this calendar to 2 weeks calendar? All entries will be lost
  2. Nếu Lịch ở chế độ 2 tuần là False:
     - Hệ thống xóa các bản ghi hiện tại của Thời gian làm việc
     - Hệ thống tạo mới các bản ghi mặc định cho tuần thứ nhất và tuần thứ hai
     - Hệ thống cập nhật trường Lịch ở chế độ 2 tuần thành True
     - Hệ thống lấy dữ liệu mặc định cho Thời gian làm việc
     - Hệ thống cập nhật tuần thứ nhất với loại tuần 0 và thứ tự 1
     - Hệ thống cập nhật tuần thứ hai với loại tuần 1 và thứ tự 26
     - Hệ thống cập nhật lại dữ liệu Thời gian làm việc
     - Hệ thống cập nhật tuần thứ nhất với loại tuần 0 và thứ tự 1
     - Hệ thống cập nhật tuần thứ hai với loại tuần 1 và thứ tự 26
     - Hệ thống cập nhật lại dữ liệu Thời gian làm việc
  3. Nếu Lịch ở chế độ 2 tuần là True:
     - Hệ thống cập nhật trường Lịch ở chế độ 2 tuần thành False
     - Hệ thống xóa các bản ghi hiện tại của Thời gian làm việc
     - Hệ thống lấy dữ liệu mặc định cho Thời gian làm việc và gán lại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Lịch ở chế độ 2 tuần và Thời gian làm việc thay đổi giá trị; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

> **Lưu ý:** Nút Switch to 2 weeks calendar chỉ hiển thị khi Lịch ở chế độ 2 tuần.

- Kích hoạt: nút Mở hợp đồng trên Nguồn lực thời gian làm việc
- Ai được chạy: Quản lý hợp đồng nhân sự. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện danh sách hợp đồng với bộ lọc lọc theo lịch làm việc và nhân viên có dữ liệu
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
| Lưu thay đổi Thời gian làm việc | "In a calendar with 2 weeks mode, all periods need to be in the sections." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

Thêm và xóa
Chưa xác định [?]

Xóa chứng từ
Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện các thao tác liên quan đến Nguồn lực thời gian làm việc, hệ thống thực hiện chuyển đổi dữ liệu sang Chi tiết ngày nghỉ của tài nguyên.

Hiện tại, dữ liệu chưa xác định [?] về việc phát sinh bút toán sang kế toán, phiếu kho, dự án hoặc lương khi thực hiện hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Settings | có | có | có | có |
| Officer: Manage all employees | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo vận hành hệ thống.

Nhóm Người dùng có quyền xem, tạo, chỉnh sửa và xóa lịch trình. Nhóm Quản trị viên hệ thống có quyền xem, tạo, chỉnh sửa và xóa lịch trình. Nhóm Nhân sự có quyền xem, tạo, chỉnh sửa và xóa lịch trình. [?]

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Thời gian làm việc | Danh sách dòng con của chứng từ | Chi tiết Công việc |
| Ngày nghỉ | Danh sách dòng con của chứng từ | Chi tiết ngày nghỉ của tài nguyên |
| Thời gian nghỉ chung | Danh sách dòng con của chứng từ | Chi tiết ngày nghỉ của tài nguyên |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/resource_calendar.md](../../_tech/nhan_su_luong/resource_calendar.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
