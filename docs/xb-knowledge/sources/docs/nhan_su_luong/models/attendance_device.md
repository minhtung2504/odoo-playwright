---
title: Dữ liệu vào/ra
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: user.attendance
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Dữ liệu vào/ra

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Dữ liệu vào/ra
- [Ai thao tác](#phân-quyền): Nhân viên và Giờ chấm công
- [Quy trình](#quy-trình): Nhập dữ liệu vào và xuất dữ liệu ra
- [Trường và công thức chính](#công-thức-tính): Hệ thống xác định ngày tính công dựa trên thời điểm chấm công của Nhân viên tại múi giờ của Nhân viên đó
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Húc hệ thống báo lỗi khi lưu thay đổi trạng thái chấm công bị xung đột hoặc khi có bản ghi trùng lặp
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Chấm công, Người dùng trên máy chấm công và Bảng thông tin chấm công không thành công

## Hỏi đáp nhanh

#### Dữ liệu vào/ra: Hệ thống xử lý thế nào nếu không có thông tin múi giờ của Nhân viên?
Cách hỏi khác: Không có múi giờ thì tính ngày công thế nào?
Hệ thống sử dụng múi giờ của người dùng hiện tại hoặc múi giờ mặc định của hệ thống. Xem mục Công thức tính.

#### Dữ liệu vào/ra: Cho ví dụ về việc xác định ngày tính công cho ca đêm.
Cách hỏi khác: Ví dụ tính ngày công ca đêm; Ví dụ cụ thể về ngày tính công.
Nhân viên A làm ca đêm ngày 01/10, kết thúc lúc 04:00 sáng ngày 02/10. Nhân viên chấm công lúc 03:30 sáng ngày 02/10. Hệ thống xác định ngày tính công là ngày 01/10. Nhân viên B chấm công vào lúc 08:00 sáng ngày 02/10. Hệ thống xác định ngày tính công là ngày 02/10. Xem mục Công thức tính.

#### Dữ liệu vào/ra: Tại sao không lưu được dữ liệu khi mã trạng thái từ máy chấm công không khớp với hệ thống?
Cách hỏi khác: Lỗi Attendance Status conflict xử lý thế nào?; Tại sao báo lỗi xung đột trạng thái?
Hệ thống báo lỗi "Attendance Status conflict! The status number from machine must match the attendance status defined in System." để đảm bảo mã trạng thái gửi từ máy chấm công trùng khớp với mã trạng thái được cấu hình trong hệ thống. Xem mục Quy tắc chặn.

#### Dữ liệu vào/ra: Tại sao hệ thống báo lỗi khi lưu dữ liệu trùng lặp?
Cách hỏi khác: Lỗi The Timestamp and User must be unique xử lý thế nào?; Tại sao không lưu được khi trùng thời điểm?
Hệ thống báo lỗi "The Timestamp and User must be unique per machine" để đảm bảo không có hai bản ghi nào trùng lặp cả về Người dùng, Máy và Thời điểm trên cùng một thiết bị. Xem mục Quy tắc chặn.

#### Dữ liệu vào/ra: Hệ thống tự động thực hiện hành động gì với dữ liệu chấm công?
Cách hỏi khác: Lịch trình chạy tự động làm gì?; Hệ thống tự động đồng bộ dữ liệu thế nào?
Hệ thống có lịch trình chạy tự động Synchronize attendances scheduler với tần suất 30 phút để thực hiện đồng bộ hóa dữ liệu chấm công. Xem mục Tự động chạy và thông báo.

#### Dữ liệu vào/ra: Cho ví dụ về cách hệ thống xác định ngày tính công cho ca đêm?
Cách hỏi khác: Ví dụ tính ngày công ca đêm?
Nhân viên A làm ca đêm ngày 01/10, kết thúc lúc 04:00 sáng ngày 02/10. Nhân viên chấm công lúc 03:30 sáng ngày 02/10. Hệ thống xác định ngày tính công là ngày 01/10. Nhân viên B chấm công vào lúc 08:00 sáng ngày 02/10. Hệ thống xác định ngày tính công là ngày 02/10.
Xem mục Công thức tính

#### Dữ liệu vào/ra: Trường Ngày tính công có tự động điền không?
Cách hỏi khác: Ngày tính công có tự động điền không?
Có, trường Ngày tính công tự động điền khi lưu.
Xem mục Giá trị tự động điền

#### Dữ liệu vào/ra: Hệ thống có đồng bộ dữ liệu chấm công tự động không?
Cách hỏi khác: Có tự động đồng bộ dữ liệu chấm công không?
Hệ thống có lịch trình chạy tự động để đồng bộ hóa dữ liệu chấm công với tần suất 30 phút.
Xem mục Tự động chạy và thông báo

#### Dữ liệu vào/ra: Dữ liệu từ máy chấm công được chuyển vào đâu?
Cách hỏi khác: Dữ liệu máy chấm công đi đâu?
Hệ thống tạo hoặc ghi dữ liệu vào chứng từ Chấm công thông qua các hành động tạo mới dữ liệu chấm công hoặc đồng bộ dữ liệu chấm công.
Xem mục Liên kết phân hệ khác

#### Dữ liệu vào/ra: Ai có quyền quản lý và xem dữ liệu chấm công?
Cách hỏi khác: Ai được quyền xem dữ liệu?
Người dùng thuộc nhóm quản lý thiết bị chấm công có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thông thường chỉ có quyền xem.
Xem mục Phân quyền

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Attendances ‣ Attendance Machines ‣ Attendance Data.

Các danh mục cần khai báo trước:
- Máy chấm công
- Người dùng thiết bị
- Trạng thái vào/ra trên Odoo
- Bản ghi chấm công
- Nhân viên
- Phòng ban
- Face Verification

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Nhập dữ liệu vào.
2. Xuất dữ liệu ra.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới dữ liệu chấm công
1. Truy cập menu Attendance Data.
2. Nhập các thông tin sau:
   - Máy chấm công
   - Người dùng thiết bị
   - Giờ chấm công
   - Trạng thái vào/ra trên máy chấm công
   - Trạng thái vào/ra trên Odoo
3. Hệ thống lưu dữ liệu vào trường Trạng thái vào/ra trên Odoo.

Dữ liệu vào/ra
- Máy chấm công: [?]
- Người dùng thiết bị: [?]
- Giờ chấm công: [?]
- Trạng thái vào/ra trên máy chấm công: [?]
- Trạng thái vào/ra trên Odoo: [?]

## Kịch bản minh họa

Mức tin cậy: [?]

### Chấm công ca đêm

Kịch bản này mô tả việc hệ thống xác định ngày tính công cho nhân viên làm ca đêm khi chấm công vào sáng ngày hôm sau.

Dữ liệu đầu vào:
*   Nhân viên: Nhân viên A
*   Giờ chấm công: 03:30 sáng ngày 02/10
*   Ca làm việc: Ca đêm ngày 01/10 (có cấu hình thời gian mở rộng cho ca đêm)

Quá trình xử lý:
1. Hệ thống lấy thời điểm chấm công của Nhân viên A tại múi giờ của nhân viên.
2. Hệ thống kiểm tra ca làm việc của ngày hôm trước (01/10).
3. Hệ thống xác định thời điểm chấm công (03:30 ngày 02/10) nằm trong khoảng thời gian cho phép mở rộng của ca đêm ngày 01/10.
4. Hệ thống gán ngày tính công là ngày của ca làm việc đó (01/10).

Dữ liệu đầu ra:
*   Ngày tính công: 01/10
*   Chứng từ được sinh: Dữ liệu chấm công được tạo mới hoặc đồng bộ vào chứng từ Chấm công.

Bút toán:
*   Chưa xác định [?]

### Chấm công ca ngày

Kịch bản này mô tả việc hệ thống xác định ngày tính công cho nhân viên làm việc bình thường vào ban ngày.

Dữ liệu đầu vào:
*   Nhân viên: Nhân viên B
*   Giờ chấm công: 08:00 sáng ngày 02/10
*   Ca làm việc: Ca ngày 02/10

Quá trình xử lý:
1. Hệ thống lấy thời điểm chấm công của Nhân viên B tại múi giờ của nhân viên.
2. Hệ thống xác định thời điểm chấm công không thuộc ca làm việc đặc biệt hoặc không thuộc khoảng thời gian mở rộng của ca đêm.
3. Hệ thống lấy ngày của thời điểm chấm công làm ngày tính công.

Dữ liệu đầu ra:
*   Ngày tính công: 02/10
*   Chứng từ được sinh: Dữ liệu chấm công được tạo mới hoặc đồng bộ vào chứng từ Chấm công.

Bút toán:
*   Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (14 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Máy chấm công | Attendance Machine | Chọn máy chấm công được sử dụng. | Tùy chỉnh Xboss |
| Người dùng thiết bị | Machine User | Chọn người dùng thiết bị. | Tùy chỉnh Xboss |
| Giờ chấm công | Timestamp | Thời điểm nhân viên thực hiện chấm công. | Tùy chỉnh Xboss |
| Trạng thái vào/ra trên máy chấm công | Machine Attendance State | Mã trạng thái máy chấm công. | Tùy chỉnh Xboss |
| Trạng thái vào/ra trên Odoo | Software Attendance State | Trạng thái chấm công trên hệ thống. | Tùy chỉnh Xboss |
| Bản ghi chấm công | HR Attendance | Liên kết với bản ghi chấm công. | Tùy chỉnh Xboss |
| Kiểu hoạt động | Activity Type | - | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên thực hiện chấm công. | Tùy chỉnh Xboss |
| Đã đồng bộ | Synced | Xác nhận dữ liệu đã đồng bộ. | Tùy chỉnh Xboss |
| Token duy nhất | Unique Token | - | Tùy chỉnh Xboss |
| Phòng ban | Department | Chọn phòng ban của nhân viên. | Tùy chỉnh Xboss |
| Geo Location | Geo Location | - | Tùy chỉnh Xboss |
| Face Verification | Face Verification | Kết quả xác minh khuôn mặt. | Tùy chỉnh Xboss |
| Ngày tính công | Attendance Date | Ngày tính công của nhân viên. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Máy chấm công | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Người dùng thiết bị | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Giờ chấm công | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trạng thái vào/ra trên máy chấm công | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trạng thái vào/ra trên Odoo | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Bản ghi chấm công | Người dùng nhập | - | - | Luôn sửa được |
| Kiểu hoạt động | Tự lấy | lấy từ Trạng thái vào/ra trên Odoo | - | Luôn sửa được |
| Nhân viên | Tự lấy | lấy từ Người dùng thiết bị | - | Luôn sửa được |
| Đã đồng bộ | Người dùng nhập | - | - | Luôn sửa được |
| Token duy nhất | Người dùng nhập | - | - | Luôn sửa được |
| Phòng ban | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Geo Location | Người dùng nhập | - | - | Luôn sửa được |
| Face Verification | Hệ thống điền | - | - | Không sửa tay |
| Ngày tính công | Tự tính | tự tính từ Nhân viên, Giờ chấm công (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Ngày tính công

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Ngày tính công

Công thức tính dựa trên thời điểm chấm công của Nhân viên và Giờ chấm công.

*   Cách tính:
    *   Hệ thống xác định ngày chấm công dựa trên thời điểm chấm công của Nhân viên tại múi giờ của Nhân viên đó.
    *   Nếu Nhân viên làm ca đêm, hệ thống kiểm tra ca làm việc của ngày hôm trước. Nếu thời điểm chấm công nằm trong khoảng thời gian cho phép mở rộng của ca đêm (cấu hình từ hệ thống), ngày chấm công sẽ được gán là ngày của ca làm việc đó.
    *   Trường hợp không có thông tin múi giờ hoặc không thuộc ca làm việc đặc biệt, ngày tính công là ngày của thời điểm chấm công.
*   Làm tròn: Không có.
*   Ngày: Tính cả ngày đầu và ngày cuối.
*   Tỷ giá: Không có.
*   Trường hợp biên:
    *   Nếu không có thông tin múi giờ của Nhân viên, hệ thống sử dụng múi giờ của người dùng hiện tại hoặc múi giờ mặc định của hệ thống.
    *   Nếu không tìm thấy ca làm việc nào khớp với điều kiện ca đêm, hệ thống mặc định lấy ngày của thời điểm chấm công.
*   Ví dụ minh họa:
    *   Nhân viên A làm ca đêm ngày 01/10, kết thúc lúc 04:00 sáng ngày 02/10. Nhân viên chấm công lúc 03:30 sáng ngày 02/10. Hệ thống xác định ngày tính công là ngày 01/10.
    *   Nhân viên B chấm công vào lúc 08:00 sáng ngày 02/10. Hệ thống xác định ngày tính công là ngày 02/10.

> **Lưu ý:** Thời gian mở rộng cho ca đêm được cấu hình trong hệ thống để xác định phạm vi thời gian chấm công thuộc về ca làm việc trước đó.

Chứng từ: Dữ liệu vào/ra

*   Dữ liệu vào:
    *   Nhân viên
    *   Giờ chấm công
*   Dữ liệu ra:
    *   Ngày tính công

[Test]

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Trạng thái vào/ra trên máy chấm công, Trạng thái vào/ra trên Odoo | "Attendance Status conflict! The status number from machine must match the attendance status defined in System." (Trạng thái chấm công bị xung đột! Mã trạng thái từ máy phải khớp với trạng thái chấm công được định nghĩa trong Hệ thống.) | Kiểm tra và đảm bảo mã trạng thái gửi từ máy chấm công trùng khớp với mã trạng thái được cấu hình trong hệ thống. |
| Lưu (ràng buộc cơ sở dữ liệu) | "The Timestamp and User must be unique per machine" (Thời điểm và Người dùng phải là duy nhất trên mỗi máy) | Đảm bảo không có hai bản ghi nào trùng lặp cả về Người dùng, Máy và Thời điểm trên cùng một thiết bị. |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Face Verification | Không xác định [?] | Không sửa tay |

Thêm và xóa chứng từ
- Thêm chứng từ: Không xác định [?]
- Xóa chứng từ: Không xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống có lịch trình chạy tự động để đồng bộ hóa dữ liệu chấm công.

Lịch trình chạy tự động
- Tên nghiệp vụ: Synchronize attendances scheduler
- Tần suất: 30 phút
- Trạng thái hoạt động: theo cấu hình khi cài [?]
- Bản ghi tác động: chưa xác định [?]
- Hành động: thực hiện đồng bộ hóa dữ liệu chấm công
- Xử lý lỗi: chưa xác định [?]

Hành động tự động
- Hành động: Synchronize HR Attendances
- Bản ghi tác động: bản ghi chấm công của người dùng
- Người nhận: chưa xác định [?]

Việc cần làm
- Hệ thống thực hiện đồng bộ hóa dữ liệu chấm công từ thiết bị.

Ghi theo dõi trên chứng từ
- Điều kiện kích hoạt: chưa xác định [?]
- Bản ghi bị tác động: chưa xác định [?]
- Người nhận: chưa xác định [?]

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện các hành động sau khi có dữ liệu từ máy chấm công:

Chấm công
Hệ thống tạo hoặc ghi dữ liệu vào chứng từ Chấm công thông qua các hành động:
- Tạo mới dữ liệu chấm công.
- Đồng bộ dữ liệu chấm công.

Người dùng trên máy chấm công
Hệ thống thực hiện hành động lấy hoặc tạo mới dữ liệu cho Người dùng trên máy chấm công.

Bảng thông tin chấm công không thành công
Hệ thống ghi dữ liệu vào Bảng thông tin chấm công không thành công khi phát hiện lỗi từ máy chấm công.

Các điều kiện cụ thể về trạng thái chứng từ, loại bút toán hoặc các trường cấu hình liên quan chưa xác định [?].

## Báo cáo liên quan

*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu: không có
*   Điều kiện chọn dòng: không có
*   Định dạng: không có
*   Khổ giấy: không có
*   Gộp bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có
*   Dữ liệu vào/ra: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| attendance devices manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm quản lý thiết bị chấm công có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thông thường chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Hệ thống kiểm tra quyền dựa trên sự kết hợp giữa quyền mẫu dữ liệu và quy tắc lọc. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty riêng biệt. Các trường, nút và menu không bị ẩn theo nhóm [?]. Một số chức năng chạy vượt phân quyền như chấm công bằng mã QR và chấm công bằng khuôn mặt.

Vai trò quản lý thiết bị chấm công có thể thực hiện các tác vụ liên quan đến thiết bị và chấm công. Người dùng thông thường có quyền xem dữ liệu [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-013 | Hệ thống thực hiện đồng bộ hóa dữ liệu chấm công của người dùng khi đạt đến giới hạn số lượng bản ghi được cấu hình. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế đồng bộ hóa dữ liệu lớn. |
| HT-H-014 | Hệ thống sử dụng quyền hệ thống để truy cập dữ liệu nhân viên và thiết bị chấm công QR, đảm bảo việc ghi nhận dữ liệu từ máy chấm công đến hệ thống được thực hiện thành công. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo tính toàn vẹn của dữ liệu chấm công từ thiết bị ngoại vi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-H-015 | Hệ thống ghi lại nhật ký lỗi khi quá trình chấm công bằng mã QR gặp lỗi. Việc sử dụng quyền hệ thống tại đây là cần thiết để đảm nhận việc ghi nhật ký lỗi cho thiết bị. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-H-016 | Hệ thống sử dụng quyền hệ thống để tìm kiếm và tạo mới liên kết giữa người dùng và thiết bị chấm công, đảm bảo việc truy cập dữ liệu liên kết với thiết bị. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-H-017 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin cấu hình công ty tại trường Cấu hình bộ sưu tập khuôn mặt. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/user_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo khi truy cập cấu hình hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/user_attendance.md](../../_tech/HCM/user_attendance.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
