---
title: Chấm công
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.attendance
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chấm công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Chấm công
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Chấm công: Hệ thống tính toán số giờ đến muộn như thế nào?
Cách hỏi khác: Cách tính giờ đến muộn; Công thức tính giờ đến muộn
Hệ thống tính toán thời gian chênh lệch giữa thời điểm Đăng nhập thực tế và thời điểm Giờ Đăng nhập hợp lệ. Công thức là (Đăng nhập - Giờ Đăng nhập hợp lệ) tính bằng giây, sau đó chia cho 3600 để đổi sang giờ. Điều kiện là Đăng nhập, Giờ Đăng nhập hợp lệ, Lịch làm việc và Số giờ làm việc hợp lệ đều có giá trị và kết quả chênh lệch lớn hơn 0.
Ví dụ: Nếu Giờ Đăng nhập hợp lệ là 08:00:00 và nhân viên Đăng nhập lúc 08:10:00, Số giờ đến muộn sẽ là 0.1666... giờ.
Xem mục Số giờ đến muộn.

#### Chấm công: Hệ thống tính toán số giờ về sớm như thế nào?
Cách hỏi khác: Cách tính giờ về sớm; Công thức tính giờ về sớm
Hệ thống tính toán thời gian chênh lệch giữa thời điểm Giờ Đăng xuất hợp lệ và thời điểm Đăng xuất thực tế. Công thức là (Giờ Đăng xuất hợp lệ - Đăng xuất) tính bằng giây, sau đó chia cho 3600 để đổi sang giờ. Điều kiện là Đăng xuất, Giờ Đăng xuất hợp lệ, Lịch làm việc và Số giờ làm việc hợp lệ đều có giá trị và kết quả chênh lệch lớn hơn 0.
Ví dụ: Nếu Giờ Đăng xuất hợp lệ là 17:00:00 và nhân viên Đăng xuất lúc 16:45:00, Số giờ về sớm sẽ là 0.25 giờ.
Xem mục Số giờ về sớm.

#### Chấm công: Làm thế nào để xem bản đồ qua nút View on Maps?
Cách hỏi khác: Nút View on Maps làm gì?; Cách xem bản đồ
Hệ thống lấy tọa độ từ trường Vĩ độ và Kinh độ của bản ghi Chấm công, sau đó tạo đường dẫn Google Maps và mở trên một cửa sổ trình duyệt mới. Kết quả là mở đường dẫn bản đồ trên trình duyệt.
Xem mục View on Maps.

#### Chấm công: Tại sao không thể lưu thay đổi thời gian Đăng xuất trước thời gian Đăng nhập?
Cách hỏi khác: Lỗi Check Out trước Check In; Tại sao không lưu được?
Vì hệ thống quy định "Check Out" time cannot be earlier than "Check In" time.
Xem mục Quy tắc chặn.

#### Chấm công: Tại sao không thể xóa bản ghi chấm công khi nó liên kết với một bản ghi công việc đã được xác nhận?
Cách hỏi khác: Lỗi xóa bản ghi; Tại sao không xóa được?
Hệ thống báo lỗi "This attendance record is linked to a validated working entry. You can't delete it." khi lưu.
Xem mục Quy tắc chặn.

#### Chấm công: Tại sao không thể xóa bản ghi chấm công liên kết với chấm công thủ công?
Cách hỏi khác: Lỗi xóa bản ghi liên kết; Tại sao không xóa được?
Hệ thống báo lỗi "You cannot delete an attendance linked to a manual attendance. Please cancel manual attendance instead." khi lưu.
Xem mục Quy tắc chặn.

#### Chấm công: Số giờ về sớm được tính như thế nào?
Cách hỏi khác: Cách tính số giờ về sớm; Công thức tính số giờ về sớm
Hệ thống tính toán thời gian chênh lệch giữa thời điểm Giờ Đăng xuất hợp lệ và thời điểm Đăng xuất thực tế. Công thức là (Giờ Đăng xuất hợp lệ - Đăng xuất) tính bằng giây, sau đó chia cho 3600 để đổi sang giờ. Điều kiện tính là Đăng xuất, Giờ Đăng xuất hợp lệ, Lịch làm việc và Số giờ làm việc hợp lệ đều có giá trị và kết quả chênh lệch lớn hơn 0.
Ví dụ: Giả sử một nhân viên có Giờ Đăng xuất hợp lệ là 17:00:00. Nhân viên này thực tế Đăng xuất lúc 16:45:00. Số giờ về sớm = (17:00:00 - 16:45:00) = 15 phút = 0.25 giờ.
Xem mục Công thức tính.

#### Chấm công: Trường Nhân viên và Đăng nhập tự lấy dữ liệu từ đâu?
Cách hỏi khác: Nhân viên và Đăng nhập tự điền từ đâu; Các trường bắt buộc khi tạo chứng từ
Khi tạo mới, Nhân viên mặc định là Nhân viên mặc định và Đăng nhập mặc định là thời điểm hiện tại. Các trường này là bắt buộc phải nhập khi tạo chứng từ.
Xem mục Giá trị tự động điền.

#### Chấm công: Khi tạo mới, các trường Chế độ và Out Mode có tự điền không?
Cách hỏi khác: Chế độ và Out Mode mặc định là gì?
Khi tạo mới, Chế độ mặc định là Thủ công và Out Mode mặc định là Thủ công.
Xem mục Giá trị tự động điền.

#### Chấm công: Hệ thống có tự động tạo bản ghi Công khi thực hiện tạo công không?
Cách hỏi khác: Liên kết với bản ghi Công; Tạo bản ghi Công
Khi thực hiện tạo công, hệ thống tạo chứng từ Công. Các bút toán Nợ/Có và các hành động cụ thể của chứng từ liên quan chưa xác định [?].
Xem mục Liên kết phân hệ khác.

#### Chấm công: Ai có quyền xem và thao tác với bản ghi chấm công?
Cách hỏi khác: Phân quyền chấm công; Ai được xem bản ghi?
Người dùng thuộc nhóm Quản trị chấm công có quyền đầy đủ trên mọi bản ghi. Nhân viên chấm công chỉ được xem và thao tác với bản ghi của nhân viên do họ quản lý hoặc chính họ. Người dùng cơ bản chỉ có quyền xem bản ghi của chính mình.
Xem mục Phân quyền.

#### Chấm công: Hệ thống có tự động đăng xuất không?
Cách hỏi khác: Chức năng Auto Check-out; Tự động chạy và thông báo
Hệ thống có thiết lập công việc tự động HR Attendance - Auto Checkout với tần suất 30 phút. Hiện tại, chức năng này đang ở trạng thái tắt. Việc chạy tự động được cấu hình theo cấu hình khi cài [?].
Xem mục Tự động chạy và thông báo.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Attendances ‣ Management ‣ Attendances để quản lý và khai báo dữ liệu.

Các danh mục cần khai báo trước bao gồm:
*   Nhân viên
*   Bộ phận
*   Thiết bị đăng nhập
*   Thiết bị đăng xuất
*   Lịch làm việc
*   Chỉnh sửa giờ ra thủ công bởi
*   Yêu cầu bổ sung chấm công

Các trường bắt buộc phải nhập khi tạo chứng từ:
*   Nhân viên
*   Đăng nhập

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
1. Xem bản đồ qua nút View on Maps.
2. Xem bản đồ qua nút View on Maps.

> **Lưu ý:** Các bước thực hiện cụ thể cho chức năng này chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xem bản đồ
1. Nhấn nút View on Maps để xem vị trí trên bản đồ.
2. Hệ thống hiển thị bản đồ dựa trên dữ liệu chấm công.

Kết quả: Người dùng xem được vị trí liên quan đến bản ghi chấm công trên bản đồ.

## Kịch bản minh họa

Nhân viên thực hiện chấm công với các thông tin sau (số liệu minh họa):
- Giờ Đăng nhập hợp lệ: 08:00:00
- Đăng nhập: 08:10:00
- Giờ Đăng xuất hợp lệ: 17:00:00
- Đăng xuất: 16:45:00

Hệ thống thực hiện các bước sau:
1. Hệ thống kiểm tra và tính toán Số giờ đến muộn.
   - Công thức: (08:10:00 - 08:00:00) = 10 phút = 0.1666... giờ.
2. Hệ thống kiểm tra và tính toán Số giờ về sớm.
   - Công thức: (17:00:00 - 16:45:00) = 15 phút = 0.25 giờ.
3. Hệ thống kiểm tra Xuyên ngày.
   - Nếu Đăng nhập và Đăng xuất nằm trên hai ngày khác nhau dựa trên Lịch làm việc của nhân viên, hệ thống xác định là Xuyên ngày.

Kết quả:
- Số giờ đến muộn: 0.1666... giờ.
- Số giờ về sớm: 0.25 giờ.
- Xuyên ngày: Xác định dựa trên Lịch làm việc.

### Kịch bản tạo mới bản ghi chấm công
Khi người dùng tạo mới bản ghi Chấm công, hệ thống thực hiện các bước sau:
1. Hệ thống xác định ngày bắt đầu và ngày kết thúc từ dữ liệu nhập vào.
2. Hệ thống tạo bản ghi Chấm công.
3. Hệ thống kiểm tra lỗi và tạo các bản ghi công việc dựa trên khoảng thời gian bắt đầu và kết thúc của bản ghi Chấm công.
4. Hệ thống cập nhật thông tin làm thêm giờ.

Kết quả:
- Hệ thống sinh bản ghi Chấm công ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Các bước thực hiện cụ thể cho chức năng này chưa xác định [?].

### Kịch bản xem vị trí trên bản đồ
Người dùng nhấn nút View on Maps trên bản ghi Chấm công:
1. Hệ thống lấy tọa độ từ trường Vĩ độ và Kinh độ của bản ghi Chấm công.
2. Hệ thống tạo đường dẫn Google Maps dựa trên tọa độ này.
3. Hệ thống mở cửa sổ trình duyệt mới để hiển thị vị trí trên bản đồ.

Kết quả:
- Mở đường dẫn bản đồ trên trình duyệt.
- Không sinh chứng từ.
- Không có bút toán.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (44 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhân viên | Employee | Chọn nhân viên thực hiện chấm công. | Chuẩn Odoo |
| Bộ phận | Department | Chọn bộ phận làm việc của nhân viên. | Chuẩn Odoo |
| Đăng nhập | Check In | Ghi nhận thời điểm đăng nhập. | Chuẩn Odoo |
| Đăng xuất | Check Out | Ghi nhận thời điểm đăng xuất. | Chuẩn Odoo |
| Giờ làm việc | Worked Hours | Số giờ làm việc thực tế. | Chuẩn Odoo |
| Màu sắc | Color | - | Chuẩn bị ghi đè |
| Làm thêm | Over Time | Số giờ làm thêm. | Chuẩn Odoo |
| Vĩ độ | Latitude | Vĩ độ tại thời điểm đăng nhập. | Chuẩn Odoo |
| Kinh độ | Longitude | Kinh độ tại thời điểm đăng nhập. | Chuẩn Odoo |
| Quốc gia | Country | Quốc gia tại thời điểm đăng nhập. | Chuẩn Odoo |
| Thành phố | City | Thành phố tại thời điểm đăng nhập. | Chuẩn Odoo |
| Địa chỉ IP | IP Address | Địa chỉ IP khi đăng nhập. | Chuẩn Odoo |
| Trình duyệt | Browser | Trình duyệt khi đăng nhập. | Chuẩn Odoo |
| Chế độ | Mode | Chế độ đăng nhập. | Chuẩn Odoo |
| Out Latitude | Out Latitude | Vĩ độ tại thời điểm đăng xuất. | Chuẩn Odoo |
| Out Longitude | Out Longitude | Kinh độ tại thời điểm đăng xuất. | Chuẩn Odoo |
| Out Country Name | Out Country Name | Quốc gia tại thời điểm đăng xuất. | Chuẩn Odoo |
| Out City | Out City | Thành phố tại thời điểm đăng xuất. | Chuẩn Odoo |
| Out Ip Address | Out Ip Address | Địa chỉ IP khi đăng xuất. | Chuẩn Odoo |
| Out Browser | Out Browser | Trình duyệt khi đăng xuất. | Chuẩn Odoo |
| Out Mode | Out Mode | Chế độ đăng xuất. | Chuẩn Odoo |
| Quá Trình Làm Thêm Giờ | Overtime Progress | Tiến độ làm thêm giờ. | Tùy chỉnh Xboss |
| Thiết bị đăng nhập | Checkin Device | Thiết bị dùng để đăng nhập. | Tùy chỉnh Xboss |
| Thiết bị đăng xuất | Checkout Device | Thiết bị dùng để đăng xuất. | Tùy chỉnh Xboss |
| Lịch làm việc | Working Schedule | Lịch làm việc áp dụng cho bản ghi. | Tùy chỉnh Xboss |
| Giờ Đăng nhập hợp lệ | Valid Check-in | Giờ đăng nhập hợp lệ theo lịch. | Tùy chỉnh Xboss |
| Giờ Đăng xuất hợp lệ | Valid Check-out | Giờ đăng xuất hợp lệ theo lịch. | Tùy chỉnh Xboss |
| Số giờ đến muộn | Late Coming Hours | The total late attendance hours counting from the Valid Check-in time to the actual check-in time. | Tùy chỉnh Xboss |
| Số giờ về sớm | Early Leave Hours | Số giờ về sớm từ giờ hợp lệ. | Tùy chỉnh Xboss |
| Số giờ làm việc hợp lệ | Valid Attendance Hours | Số giờ làm việc hợp lệ theo lịch. | Tùy chỉnh Xboss |
| Tự động ghi nhận giờ ra | Auto Check-out | Tự động ghi nhận giờ ra. | Tùy chỉnh Xboss |
| Chỉnh sửa giờ ra thủ công bởi | Manual Checkout Modification By | Người dùng chỉnh sửa giờ ra thủ công. | Tùy chỉnh Xboss |
| Xuyên ngày | Days Crossing | Đánh dấu bản ghi làm việc xuyên ngày. | Tùy chỉnh Xboss |
| Yêu cầu bổ sung chấm công | Manual Attendance | Liên kết với yêu cầu bổ sung chấm công. | Tùy chỉnh Xboss |
| Dòng kế hoạch tăng ca | Overtime Plan Lines | Các dòng kế hoạch tăng ca. | Tùy chỉnh Xboss |
| Kế hoạch Tăng ca | Overtime Plans | Các kế hoạch tăng ca. | Tùy chỉnh Xboss |
| Ngày tính công | Attendance Date | Ngày tính công của bản ghi. | Tùy chỉnh Xboss |
| Là chấm công QR | Is QR Attendance | Đánh dấu loại chấm công bằng QR. | Tùy chỉnh Xboss |
| Partner Name | Partner Name | - | Tùy chỉnh Xboss |
| Color | Color | Màu sắc bổ sung. | Tùy chỉnh Xboss |
| Active | Active | - | Tùy chỉnh Xboss |
| Old Checkin | Old Checkin | Lưu thời điểm điểm danh vào. | Tùy chỉnh Xboss |
| Old Checkout | Old Checkout | Lưu thời điểm điểm danh ra. | Tùy chỉnh Xboss |
| Is Overide Manual | Is Overide Manual | Xác định việc ghi đè thủ công. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhân viên | Người dùng nhập | mặc định _default_employee | Luôn bắt buộc | Luôn sửa được |
| Bộ phận | Tự lấy | lấy từ Nhân viên | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đăng nhập | Người dùng nhập | mặc định fields.Datetime.now | Luôn bắt buộc | Luôn sửa được |
| Đăng xuất | Người dùng nhập | - | - | Luôn sửa được |
| Giờ làm việc | Tự tính | tự tính từ Đăng nhập, Đăng xuất, Nhân viên (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Màu sắc | Tự tính | tự tính | - | Luôn sửa được |
| Làm thêm | Tự tính | tự tính từ Giờ làm việc (có lưu) | - | Luôn sửa được |
| Vĩ độ | Hệ thống điền | - | - | Không sửa tay |
| Kinh độ | Hệ thống điền | - | - | Không sửa tay |
| Quốc gia | Hệ thống điền | - | - | Không sửa tay |
| Thành phố | Hệ thống điền | - | - | Không sửa tay |
| Địa chỉ IP | Hệ thống điền | - | - | Không sửa tay |
| Trình duyệt | Hệ thống điền | - | - | Không sửa tay |
| Chế độ | Hệ thống điền | mặc định Thủ công | - | Không sửa tay |
| Out Latitude | Hệ thống điền | - | - | Không sửa tay |
| Out Longitude | Hệ thống điền | - | - | Không sửa tay |
| Out Country Name | Hệ thống điền | - | - | Không sửa tay |
| Out City | Hệ thống điền | - | - | Không sửa tay |
| Out Ip Address | Hệ thống điền | - | - | Không sửa tay |
| Out Browser | Hệ thống điền | - | - | Không sửa tay |
| Out Mode | Hệ thống điền | mặc định Thủ công | - | Không sửa tay |
| Quá Trình Làm Thêm Giờ | Tự tính | tự tính | - | Luôn sửa được |
| Thiết bị đăng nhập | Hệ thống điền | - | - | Không sửa tay |
| Thiết bị đăng xuất | Hệ thống điền | - | - | Không sửa tay |
| Lịch làm việc | Tự tính | tự tính từ Nhân viên, Đăng nhập, Đăng xuất, Nhân viên (có lưu) | - | Luôn sửa được |
| Giờ Đăng nhập hợp lệ | Tự tính | tự tính từ Nhân viên, Đăng nhập, Đăng xuất, Nhân viên (có lưu) | - | Luôn sửa được |
| Giờ Đăng xuất hợp lệ | Tự tính | tự tính từ Nhân viên, Đăng nhập, Đăng xuất, Nhân viên (có lưu) | - | Luôn sửa được |
| Số giờ đến muộn | Tự tính | tự tính từ Lịch làm việc, Đăng nhập, Giờ Đăng nhập hợp lệ, Số giờ làm việc hợp lệ (có lưu) | - | Luôn sửa được |
| Số giờ về sớm | Tự tính | tự tính từ Lịch làm việc, Đăng xuất, Giờ Đăng xuất hợp lệ, Số giờ làm việc hợp lệ (có lưu) | - | Luôn sửa được |
| Số giờ làm việc hợp lệ | Tự tính | tự tính từ Lịch làm việc, Đăng nhập, Đăng xuất, Nhân viên (có lưu) | - | Luôn sửa được |
| Tự động ghi nhận giờ ra | Hệ thống điền | - | - | Không sửa tay |
| Chỉnh sửa giờ ra thủ công bởi | Hệ thống điền | - | - | Không sửa tay |
| Xuyên ngày | Tự tính | tự tính từ Lịch làm việc, Đăng nhập, Đăng xuất (có lưu) | - | Luôn sửa được |
| Yêu cầu bổ sung chấm công | Người dùng nhập | - | - | Luôn sửa được |
| Dòng kế hoạch tăng ca | Hệ thống điền | - | - | Không sửa tay |
| Kế hoạch Tăng ca | Hệ thống điền | - | - | Không sửa tay |
| Ngày tính công | Người dùng nhập | - | - | Luôn sửa được |
| Là chấm công QR | Người dùng nhập | - | - | Luôn sửa được |
| Partner Name | Người dùng nhập | - | - | Luôn sửa được |
| Color | Người dùng nhập | - | - | Luôn sửa được |
| Active | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Old Checkin | Người dùng nhập | - | - | Luôn sửa được |
| Old Checkout | Người dùng nhập | - | - | Luôn sửa được |
| Is Overide Manual | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Chế độ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ki-ốt | - |
| Systray | - |
| Thủ công | - |

Giá trị của Out Mode:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ki-ốt | - |
| Systray | - |
| Thủ công | - |

## Giá trị tự động điền

Lúc tạo mới:
- Nhân viên: mặc định _default_employee
- Đăng nhập: mặc định fields.Datetime.now
- Chế độ: mặc định Thủ công
- Out Mode: mặc định Thủ công
- Active: mặc định True

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Giờ làm việc, Làm thêm, Lịch làm việc, Giờ Đăng nhập hợp lệ, Giờ Đăng xuất hợp lệ, Số giờ đến muộn, Số giờ về sớm, Số giờ làm việc hợp lệ, Xuyên ngày

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| View on Maps | luôn hiện | - | Chuẩn Odoo | có |
| View on Maps | luôn hiện | - | Chuẩn Odoo | có |

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định các ngày bắt đầu và ngày kết thúc từ dữ liệu nhập vào.
  2. Hệ thống tạo bản ghi Chấm công.
  3. Hệ thống kiểm tra lỗi và tạo các bản ghi công việc dựa trên khoảng thời gian bắt đầu và kết thúc của bản ghi Chấm công.
  4. Hệ thống cập nhật thông tin làm thêm giờ.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh bản ghi Chấm công ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### View on Maps
- Kích hoạt: nút View on Maps trên Chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy tọa độ từ trường Vĩ độ và Kinh độ của bản ghi Chấm công.
  2. Hệ thống tạo đường dẫn Google Maps dựa trên tọa độ này.
  3. Hệ thống mở đường dẫn trên một cửa sổ trình duyệt mới.
- Dữ liệu tự lấy: Vĩ độ và Kinh độ lấy từ bản ghi Chấm công
- Kết quả: mở cửa sổ trình duyệt mới hiển thị vị trí trên bản đồ; không sinh chứng từ; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### View on Maps
- Kích hoạt: nút View on Maps trên Chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy tọa độ từ trường Vĩ độ và Kinh độ của bản ghi Chấm công.
  2. Hệ thống tạo đường dẫn Google Maps dựa trên tọa độ này.
  3. Hệ thống mở cửa sổ mới để hiển thị vị trí trên bản đồ.
- Dữ liệu tự lấy: Vĩ độ và Kinh độ lấy từ bản ghi Chấm công
- Kết quả: mở đường dẫn bản đồ trên trình duyệt
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Xuyên ngày
Hệ thống kiểm tra xem thời điểm Đăng nhập và Đăng xuất có nằm trên hai ngày khác nhau dựa trên Lịch làm việc của nhân viên hay không.
- Công thức: Nếu `DATE(Đăng nhập)` khác `DATE(Đăng xuất)` thì kết quả là Xuyên ngày.
- Trường hợp biên: Nếu Đăng nhập hoặc Đăng xuất trống, kết quả là không xuyên ngày.

Số giờ đến muộn
Hệ thống tính toán thời gian chênh lệch giữa thời điểm Đăng nhập thực tế và thời điểm Giờ Đăng nhập hợp lệ.
- Công thức: `(Đăng nhập - Giờ Đăng nhập hợp lệ)` tính bằng giây, sau đó chia cho 3600 để đổi sang giờ.
- Điều kiện: Chỉ tính khi Đăng nhập, Giờ Đăng nhập hợp lệ, Lịch làm việc và Số giờ làm việc hợp lệ đều có giá trị và kết quả chênh lệch lớn hơn 0.
- Làm tròn: Kết quả được giữ nguyên số thập phân từ phép chia.

Số giờ về sớm
Hệ thống tính toán thời gian chênh lệch giữa thời điểm Giờ Đăng xuất hợp lệ và thời điểm Đăng xuất thực tế.
- Công thức: `(Giờ Đăng xuất hợp lệ - Đăng xuất)` tính bằng giây, sau đó chia cho 3600 để đổi sang giờ.
- Điều kiện: Chỉ tính khi Đăng xuất, Giờ Đăng xuất hợp lệ, Lịch làm việc và Số giờ làm việc hợp lệ đều có giá trị và kết quả chênh lệch lớn hơn 0.
- Làm tròn: Kết quả được giữ nguyên số thập phân từ phép chia.

Quá Trình Làm Thêm Giờ
- Không có.

Làm thêm
- Không có.

Ví dụ minh họa
Giả sử một nhân viên có Giờ Đăng nhập hợp lệ là 08:00:00. Nhân viên này thực tế Đăng nhập lúc 08:10:00.
- Số giờ đến muộn = (08:10:00 - 08:00:00) = 10 phút = 0.1666... giờ.

Giả sử một nhân viên có Giờ Đăng xuất hợp lệ là 17:00:00. Nhân viên này thực tế Đăng xuất lúc 16:45:00.
- Số giờ về sớm = (17:00:00 - 16:45:00) = 15 phút = 0.25 giờ.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You cannot delete an attendance linked to a manual attendance. Please cancel manual attendance instead." | [?] |
| Lưu | "This attendance record is linked to a validated working entry. You can't delete it." | [?] |
| Lưu thay đổi Đăng nhập, Đăng xuất | ""Check Out" time cannot be earlier than "Check In" time." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Bộ phận | Không sửa tay (tự tính hoặc tự lấy) |
| Giờ làm việc | Không sửa tay (tự tính hoặc tự lấy) |
| Vĩ độ | Không sửa tay |
| Kinh độ | Không sửa tay |
| Quốc gia | Không sửa tay |
| Thành phố | Không sửa tay |
| Địa chỉ IP | Không sửa tay |
| Trình duyệt | Không sửa tay |
| Chế độ | Không sửa tay |
| Out Latitude | Không sửa tay |
| Out Longitude | Không sửa tay |
| Out Country Name | Không sửa tay |
| Out City | Không sửa tay |
| Out Ip Address | Không sửa tay |
| Out Browser | Không sửa tay |
| Out Mode | Không sửa tay |
| Thiết bị đăng nhập | Không sửa tay |
| Thiết bị đăng xuất | Không sửa tay |
| Tự động ghi nhận giờ ra | Không sửa tay |
| Chỉnh sửa giờ ra thủ công bởi | Không sửa tay |
| Dòng kế hoạch tăng ca | Không sửa tay |
| Kế hoạch Tăng ca | Không sửa tay |

Chi tiết thêm/xóa:
- Hệ thống cho phép thêm và xóa Chấm công khi chưa xác định [?].

Xóa chứng từ:
- Hệ thống cho phép xóa Chấm công ở trạng thái chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống có thiết lập công việc tự động HR Attendance - Auto Checkout với tần suất 30 phút. Hiện tại, chức năng này đang ở trạng thái tắt. Việc chạy tự động được cấu hình theo cấu hình khi cài [?].

Hệ thống hỗ trợ các hành động tự động sau trên chứng từ Chấm công:
* Revalidation: Thực hiện tính toán lại trạng thái chấm công.
* Auto Check-out: Thực hiện tự động đăng xuất.

Các hành động này được gắn vào thực đơn hành động của chứng từ Chấm công.

Hệ thống ghi vết thay đổi cho các trường:
* Đăng nhập
* Đăng xuất

## Liên kết phân hệ khác

Khi thực hiện các thao tác trên chứng từ Chấm công, hệ thống tự động tạo hoặc cập nhật các chứng từ liên quan sau:

### Tạo bản ghi Có mặt quá giờ
Khi thực hiện cập nhật quá giờ, hệ thống tạo chứng từ Có mặt quá giờ.

### Tạo và hủy bản ghi Công
Khi thực hiện tạo công, hệ thống tạo chứng từ Công.
Khi thực hiện hủy công, hệ thống cập nhật hoặc xử lý chứng từ Công.

Các bút toán Nợ/Có và các hành động cụ thể của chứng từ liên quan chưa xác định [?].

## Báo cáo liên quan

*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: không có
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| hr attendance manager | có | có | có | có |
| hr attendance officer | có | có | có | có |
| hr attendance own reader | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị chấm công có quyền đầy đủ trên mọi bản ghi. Nhân viên chấm công chỉ được xem và thao tác với bản ghi của nhân viên do họ quản lý hoặc chính họ. Người dùng cơ bản chỉ có quyền xem bản ghi của chính mình.

Quy tắc lọc bản ghi áp dụng cho mọi người để đảm bảo dữ liệu công ty hiện tại được hiển thị đúng. Đối với các nhóm cụ thể, quy tắc lọc chỉ cần thỏa mãn một trong các điều kiện. Hệ thống kiểm tra trường công ty trên bản ghi để lọc dữ liệu theo công ty. Các nhóm quyền khác nhau sẽ quyết định việc hiển thị hoặc ẩn các nút và menu trên giao diện.

Các chức năng như cập nhật làm thêm giờ, ghi, lấy hợp đồng nhân viên, xóa ngoại trừ bản ghi đã xác nhận, tạo bản ghi công việc và hủy bản ghi công việc có thể chạy vượt phân quyền.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-011 | Hệ thống sử dụng quyền hệ thống để truy cập danh sách hợp đồng của nhân viên nhằm đảm bảo lấy được đầy đủ dữ liệu hợp đồng hiện tại. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu hợp chưa xác định [?]. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để truy cập dữ liệu nhân sự. |
| HT-H-012 | Hệ thống kiểm tra và ngăn chặn việc xóa bản ghi chấm công nếu bản ghi đó đã được liên kết với một bản ghi công việc đã được xác nhận. | Đảm bảo tính toàn vẹn của dữ liệu chấm công và công việc. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_attendance.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_attendance.md](../../_tech/HCM/hr_attendance.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
