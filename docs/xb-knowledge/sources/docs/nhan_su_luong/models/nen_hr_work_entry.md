---
title: Loại công
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.work.entry
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Loại công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các bản ghi công việc
- [Ai thao tác](#phân-quyền): Người dùng hệ thống, Người dùng nhân sự, Người dùng cơ bản
- [Quy trình](#quy-trình): Nháp đến Đã xác nhận hoặc Xung đột hoặc Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Tạo mới, Lưu thay đổi, Refuse Time Off, Approve Time Off
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Trạng thái, Lưu, Lưu (ràng buộc cơ sở dữ liệu)
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Loại công: Bấm nút Refuse Time Off thì hệ thống làm gì?
Cách hỏi khác: Nút từ chối làm gì?; Chức năng Refuse Time Off
Hệ thống thực hiện hành động từ chối yêu cầu nghỉ phép. Điều kiện trước khi bấm nút là trạng thái khác Xung đột hoặc không Ngày nghỉ.
Xem mục Nút bấm và chức năng.

#### Loại công: Tại sao hệ thống báo lỗi khi tạo mới loại công?
Cách hỏi khác: Lỗi tạo mới; Tại sao không tạo được
Hệ thống báo lỗi nếu loại công đã có nhật ký công việc ở trạng thái Đã xác nhận hoặc Đã hủy. Hệ thống cũng báo lỗi nếu nhân viên không có hợp đồng hoặc có nhiều hợp đồng trùng lặp trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
Xem mục Nút bấm và chức năng.

#### Loại công: Nếu xóa một loại công thì hệ thống kiểm tra những gì?
Cách hỏi khác: Điều kiện xóa; Kiểm tra khi xóa
Hệ thống kiểm tra đồng bộ phiếu lương, tính toán lại các phiếu lương đang ở trạng thái Nháp, đánh dấu các bản ghi cần tính toán lại và kiểm tra các ràng buộc liên quan đến làm thêm giờ và điểm danh.
Xem mục Sửa và xóa theo trạng thái.

#### Loại công: Làm thế nào để xử lý khi hệ thống báo lỗi "Please validate the work entry with a work log"?
Cách hỏi khác: Xử lý lỗi validate; Cách xử lý lỗi work log
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Loại công: Khi thay đổi trường Nhân viên, Từ hoặc Đến thì hệ thống tự động điền gì?
Cách hỏi khác: Tự động điền hợp đồng; Đổi nhân viên thì gì hiện ra
Hệ thống tự động điền Hợp đồng.
Xem mục Giá trị tự động điền.

#### Loại công: Khi tạo mới, trường Hợp đồng được lấy từ đâu?
Cách hỏi khác: Hợp đồng lấy từ đâu; Trường hợp đồng lấy từ đâu
Hệ thống lấy từ ngày bắt đầu và ngày kết thúc của loại công. Hệ thống xác định hợp đồng hiện tại của nhân viên dựa trên ngày bắt đầu và ngày kết thúc. Xem mục Tạo mới.

#### Loại công: Hệ thống tự động điền trường nào khi chọn hoặc đổi Nhân viên, Từ, Đến?
Cách hỏi khác: Đổi nhân viên thì trường nào tự điền; Khi đổi từ đến thì hệ thống điền gì
Hệ thống tự điền trường Hợp đồng. Xem mục Giá trị tự động điền.

#### Loại công: Các trường nào được hệ thống tự động điền khi lưu?
Cách hỏi khác: Lưu thì trường nào tự điền; Khi lưu hệ thống điền gì
Hệ thống tự điền các trường: Công ty (gán thêm khi lưu mới), Tên, Đến, Thời hạn, Các xung đột, Thời lượng (Ngày), Ngày bắt đầu, Ngày kết thúc. Xem mục Giá trị tự động điền.

#### Loại công: Ai có quyền xem, tạo và chỉnh sửa bản ghi?
Cách hỏi khác: Ai được quyền chỉnh sửa; Ai có quyền tạo bản ghi
Người dùng nhân sự có quyền xem, tạo và chỉnh sửa bản ghi. Người dùng hệ thống có quyền đầy đủ trên mọi bản ghi. Xem mục Phân quyền.

#### Loại công: Hệ thống có tự động tính toán lại các bản ghi nào khi lưu thay đổi không?
Cách hỏi khác: Lưu thay đổi có tính toán lại không; Hệ thống tính toán lại gì khi lưu
Hệ thống tính toán lại các bản ghi nhật ký công việc liên quan đến làm thêm giờ nếu có thay đổi về dòng làm thêm giờ hoặc điểm danh. Hệ thống tính toán lại bảng lương cho các phiếu lương đang ở trạng thái Nháp. Xem mục Lưu thay đổi.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Work Entries để quản lý các bản ghi công việc.

Các danh mục cần khai báo trước bao gồm:
*   Nhân viên
*   Loại công việc
*   Công ty
*   Bộ phận
*   Hợp đồng
*   Ngày nghỉ
*   Dòng tăng ca
*   Vào/Ra
*   Lập kế hoạch khung giờ
*   Nguồn lực nghỉ
*   Bảng công
*   Sync From Company

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã xác nhận / Xung đột / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã xác nhận | Approve Time Off | - | Trạng thái khác Xung đột hoặc không Ngày nghỉ hoặc Trạng thái là validate |
| Nháp | Xung đột | Refuse Time Off | - | Trạng thái khác Xung đột hoặc không Ngày nghỉ |

> **Lưu ý:** Các quyền hạn và trường thông tin thay đổi khi bấm nút chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Work Entries.
2. Chọn tạo mới loại công.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Nhân viên
   - Từ
   - Công ty
   - Hợp đồng
4. Nhấn nút Approve Time Off để xác nhận.

### Từ chối
1. Truy cập menu Work Entries.
2. Chọn loại công có trạng thái khác Xung đột hoặc không Ngày nghỉ.
3. Nhấn nút Refuse Time Off.

### Phê duyệt
1. Truy cập menu Work Entries.
2. Chọn loại công có trạng thái khác Xung đột hoặc không Ngày nghỉ hoặc có trạng thái là validate.
3. Nhấn nút Approve Time Off.

## Kịch bản minh họa

Kịch bản này mô tả quá trình tạo mới một loại công và phê duyệt ngay lập tức.

1. Người dùng nhập các thông tin cơ bản cho loại công mới.
2. Hệ thống tự động lấy thông tin Công ty từ hồ sơ nhân viên và xác định Hợp đồng dựa trên ngày bắt đầu và ngày kết thúc của loại công.
3. Hệ thống kiểm tra điều kiện:
   - Nhân viên phải có hợp đồng trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
   - Loại công không được có nhật ký công việc nào đang ở trạng thái Đã xác nhận hoặc Đã hủy.
4. Hệ thống xác định múi giờ từ lịch làm việc của hợp đồng để quy đổi ngày bắt đầu và ngày kết thúc.
5. Hệ thống tìm kiếm các nhật ký công việc của nhân viên có trạng thái Nháp trong khoảng thời gian trùng lặp với loại công mới tạo và đánh dấu để tính toán lại.
6. Nếu loại công có dòng làm thêm giờ và chế độ ghi nhận là chuyên cần, hệ thống tính toán lại các ID chuyên cần liên quan.
7. Hệ thống tạo mới loại công ở trạng thái Nháp.
8. Người dùng nhấn nút Approve Time Off để chuyển trạng thái sang Đã xác nhận.
9. Hệ thống sinh ra loại công và thực hiện bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Ngày bắt đầu: 01/01/2024
- Ngày kết thúc: 01/01/2024
- Trạng thái ban đầu: Nháp
- Trạng thái cuối cùng: Đã xác nhận

### Cập nhật loại công và xử lý xung đột

Kịch bản này mô tả việc cập nhật thông tin loại công và hệ thống tự động xử lý khi phát hiện trùng lặp thời gian.

1. Người dùng chỉnh sửa thông tin trên loại công đang ở trạng thái Nháp.
2. Hệ thống kiểm tra và đồng bộ hóa phiếu lương: Nếu các trường liên quan đến việc đồng bộ hóa phiếu lương bị thay đổi, hệ thống kiểm tra xem có phiếu lương nào đang ở trạng thái Đã xác nhận hoặc Hoàn thành có liên quan đến nhật ký công việc này không.
3. Hệ thống kiểm tra xung đột: Hệ thống kiểm tra các nhật ký công việc khác của cùng một nhân viên trong khoảng thời gian trùng lặp.
4. Nếu phát hiện xung đột, hệ thống cập nhật trạng thái Xung đột cho các bản ghi liên quan.
5. Hệ thống đánh dấu các bản ghi cần tính toán lại.
6. Hệ thống tính toán lại các bản ghi nhật ký công việc liên quan đến làm thêm giờ nếu có thay đổi về dòng làm thêm giờ hoặc điểm danh.
7. Hệ thống tính toán lại bảng lương cho các phiếu lương đang ở trạng trạng thái Nháp.
8. Hệ thống lưu các thay đổi vào cơ sở dữ liệu.

Số liệu minh họa:
- Trạng thái ban đầu: Nháp
- Trạng thái sau khi cập nhật: Xung đột

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (26 trường); 3 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên loại công việc hoặc nhân viên. | Chuẩn Odoo |
| Nhân viên | Employee Id | Chọn nhân viên thực hiện công việc. | Chuẩn Odoo |
| Từ | From | Chọn thời điểm bắt đầu. | Chuẩn Odoo |
| Đến | To | Chọn thời điểm kết thúc. | Chuẩn Odoo |
| Thời hạn | Duration | Nhập thời lượng thực hiện. | Chuẩn Odoo |
| Loại công việc | Work Entry Type Id | Chọn loại công việc. | Chuẩn Odoo |
| Mã lương | Code | Nhập mã lương. | Chuẩn Odoo |
| Mã bên ngoài | External Code | Nhập mã bên ngoài. | Chuẩn Odoo |
| Màu sắc | Color | Chọn màu sắc hiển thị. | Chuẩn Odoo |
| Trạng thái | State | Xem trạng thái bản ghi. | Chuẩn Odoo |
| Công ty | Company | Chọn công ty quản lý. | Chuẩn Odoo |
| Bộ phận | Department Id | Chọn bộ phận làm việc. | Chuẩn Odoo |
| Hợp đồng | Contract | Chọn hợp đồng liên quan. | Chuẩn bị ghi đè |
| Ngày nghỉ | Time Off | Chọn ngày nghỉ. | Chuẩn Odoo |
| Trạng thái | Leave State | Xem trạng thái ngày nghỉ. | Chuẩn Odoo |
| Thời lượng (Ngày) | Duration (Days) | Nhập thời lượng tính bằng ngày. | Tùy chỉnh Xboss |
| Dòng tăng ca | Overtime Line | Chọn dòng tăng ca. | Tùy chỉnh Xboss |
| Vào/Ra | Attendance | Chọn dữ liệu chuyên cần. | Tùy chỉnh Xboss |
| Lập kế hoạch khung giờ | Planning Slot Id | Chọn khung giờ lập kế hoạch. | Tùy chỉnh Xboss |
| Nguồn lực nghỉ | Resource Time Off | Chọn chi tiết nguồn lực nghỉ. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Date Start Gantt | Chọn ngày bắt đầu trên biểu đồ. | Tùy chỉnh Xboss |
| Ngày kết thúc | Date Stop Gantt | Chọn ngày kết thúc trên biểu đồ. | Tùy chỉnh Xboss |
| Phiếu lương | Paylips | - | Tùy chỉnh Xboss |
| Phiếu công | Work Logs | - | Tùy chỉnh Xboss |
| Bảng công | Batch Id | Chọn bảng công. | Tùy chỉnh Xboss |
| Sync From Company | Sync From Company | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | tự tính từ Loại công việc, Nhân viên (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái là Đã xác nhận |
| Nhân viên | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Từ | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Đến | Tự tính | tự tính từ Từ, Thời hạn, Từ, Thời hạn (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Thời hạn | Tự tính | tự tính từ Đến, Từ (có lưu) | - | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Loại công việc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái là Đã xác nhận |
| Mã lương | Tự lấy | lấy từ Loại công việc | - | Luôn sửa được |
| Mã bên ngoài | Tự lấy | lấy từ Loại công việc | - | Luôn sửa được |
| Màu sắc | Tự lấy | lấy từ Loại công việc | - | Không sửa tay (tự tính hoặc tự lấy) |
| Trạng thái | Người dùng nhập | mặc định Nháp | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Bộ phận | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Hợp đồng | Người dùng nhập | điền khi đổi Nhân viên, Từ, Đến | Luôn bắt buộc | Luôn sửa được |
| Ngày nghỉ | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái | Tự lấy | lấy từ Ngày nghỉ | - | Luôn sửa được |
| Thời lượng (Ngày) | Tự tính | tự tính từ Thời hạn, Từ, Đến, Thời hạn (có lưu) | - | Luôn sửa được |
| Dòng tăng ca | Người dùng nhập | - | - | Luôn sửa được |
| Vào/Ra | Người dùng nhập | - | - | Luôn sửa được |
| Lập kế hoạch khung giờ | Người dùng nhập | - | - | Luôn sửa được |
| Nguồn lực nghỉ | Người dùng nhập | - | - | Luôn sửa được |
| Ngày bắt đầu | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc (có lưu) | - | Luôn sửa được |
| Ngày kết thúc | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc (có lưu) | - | Luôn sửa được |
| Phiếu lương | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu công | Người dùng nhập | - | - | Luôn sửa được |
| Bảng công | Tự lấy | lấy từ Phiếu công | - | Luôn sửa được |
| Sync From Company | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Đang chờ xử lý |
| Đã xác nhận | - |
| Xung đột | Đường nghỉ phép được yêu cầu bởi nhiều người |
| Đã hủy | Đất được hủy bỏ |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Loại công việc: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Nháp
- Công ty: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhân viên, Từ, Đến: hệ thống điền Hợp đồng

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty (gán thêm khi lưu mới), Tên, Đến, Thời hạn, Các xung đột, Thời lượng (Ngày), Ngày bắt đầu, Ngày kết thúc

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Refuse Time Off | ẩn khi Trạng thái khác Xung đột hoặc không Ngày nghỉ | - | Chuẩn Odoo | có |
| Approve Time Off | ẩn khi Trạng thái khác Xung đột hoặc không Ngày nghỉ hoặc Trạng thái là validate | - | Chuẩn Odoo | có |

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: Quản trị viên Nhân sự. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Nhân viên phải có hợp đồng trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Thiếu thì hệ thống báo "Người dùng không có hợp đồng từ ngày... đến ngày..." hoặc "Người dùng có nhiều hợp đồng từ ngày... đến ngày... Một loại công không thể trùng lặp nhiều hợp đồng."
- Các bước xử lý:
  1. Hệ thống xác định công ty dựa trên nhân viên và gán vào loại công.
  2. Hệ thống xác định hợp đồng hiện tại của nhân viên dựa trên ngày bắt đầu và ngày kết thúc.
  3. Hệ thống kiểm tra nếu loại công có nhật ký công việc nào đang ở trạng thái Đã xác nhận hoặc Đã hủy thì báo lỗi: "You cannot create a work entry with a work log that has been verified"
  4. Hệ thống xác định múi giờ từ lịch làm việc của hợp đồng để quy đổi ngày bắt đầu và ngày kết thúc.
  5. Hệ thống tìm kiếm các nhật ký công việc của nhân viên có trạng thái Nháp trong khoảng thời gian trùng lặp với loại công mới tạo.
  6. Hệ thống đánh dấu các nhật ký công việc này để tính toán lại.
  7. Nếu loại công có dòng làm thêm giờ và chế độ ghi nhận là chuyên cần, hệ thống sẽ tính toán lại các ID chuyên cần liên quan.
- Dữ liệu tự lấy: công ty lấy từ nhân viên; hợp đồng lấy từ ngày bắt đầu và ngày kết thúc của loại công
- Kết quả: tạo mới loại công ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter; gọi hệ thống tính toán lại nhật ký công việc
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: Người dùng nội bộ. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Nháp, Xung đột, Đã hủy
- Các bước xử lý:
  1. Kiểm tra và đồng bộ hóa phiếu lương: Nếu các trường liên quan đến việc đồng bộ hóa phiếu lương bị thay đổi, hệ thống kiểm tra xem có phiếu lương nào đang ở trạng thái Đã xác nhận hoặc Hoàn thành có liên quan đến nhật ký công việc này không. Nếu có, hệ thống báo lỗi và yêu cầu kiểm tra lại.
  2. Kiểm tra xung đột: Hệ thống kiểm tra các nhật ký công việc khác của cùng một nhân viên trong khoảng thời gian trùng lặp. Nếu phát hiện xung đột, hệ thống sẽ cập nhật trạng thái Xung đột cho các bản ghi liên quan.
  3. Kiểm tra điều kiện hủy:
    - Nếu trạng thái chuyển sang Đã hủy, hệ thống kiểm tra xem có nhật ký công việc nào liên quan đến làm thêm giờ hợp lệ không. Nếu có, hệ thống báo lỗi và yêu cầu xử lý làm thêm giờ trước khi xóa.
    - Nếu tùy chọn kiểm tra điểm danh được bật và trạng thái chuyển sang Đã hủy, hệ thống kiểm tra xem có nhật ký công việc nào liên quan đến điểm danh hợp lệ không. Nếu có, hệ thống báo lỗi và yêu cầu xử lý điểm danh trước khi xóa.
    - Nếu trạng thái chuyển sang Đã hủy, hệ thống tự động thực hiện hành động từ chối cho các đơn xin nghỉ phép liên quan mà chưa bị từ chối.
  4. Cập nhật trạng thái hoạt động: Nếu trường Hoạt động được thay đổi, hệ thống tự động cập nhật trạng thái tương ứng (Nháp nếu hoạt động, Đã hủy nếu không hoạt động).
  5. Cập nhật trạng thái Nháp: Nếu trạng thái chuyển thành Nháp, hệ thống đảm bảo trường Hoạt động được đặt là True.
  6. Ghi nhận và đánh dấu tính toán lại: Hệ thống kiểm tra trạng thái nhật ký công việc và đánh dấu các bản ghi cần tính toán lại.
  7. Thực thi lưu thay đổi: Hệ thống thực hiện lưu các thay đổi vào cơ sở dữ liệu.
  8. Tính toán lại dữ liệu:
    - Hệ thống tính toán lại các bản ghi nhật ký công việc liên quan đến làm thêm giờ nếu có thay đổi về dòng làm thêm giờ hoặc điểm danh.
    - Hệ thống tính toán lại bảng lương cho các phiếu lương đang ở trạng thái Nháp.
- Dữ liệu tự lấy: -
- Kết quả: các trường thay đổi giá trị; sinh không có; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Refuse Time Off
- Kích hoạt: nút Refuse Time Off trên Loại công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Xung đột hoặc không Ngày nghỉ.
- Các bước xử lý:
  1. Hệ thống thực hiện hành động từ chối yêu cầu nghỉ phép.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve Time Off
- Kích hoạt: nút Approve Time Off trên Loại công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Xung đột hoặc không Ngày nghỉ hoặc Trạng thái là Đã xác nhận.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu yêu cầu nghỉ phép đã được xác nhận một lần thì thực hiện hành động xác nhận.
  2. Nếu yêu cầu nghỉ phép chưa được xác nhận, hệ thống thực hiện hành động phê duyệt.
  3. Nếu loại hình xác nhận là cả hai, hệ thống thực hiện hành động xác nhận thêm một lần nữa.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Trạng thái | "Please validate the work entry with a work log" | [?] |
| Lưu | "You cannot change the work entry that has been verified by a work log" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Work entry must end. Please define an end date or a duration." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Starting time should be before end time." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Validated work entries cannot overlap" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên | Đã xác nhận | Khóa |
| Nhân viên | Khác Nháp | Khóa |
| Từ | Khác Nháp hoặc luôn khóa trên một số màn hình | Khóa |
| Đến | Khác Nháp hoặc luôn khóa trên một số màn hình | Khóa |
| Thời hạn | Khác Nháp hoặc luôn khóa trên một số màn hình | Khóa |
| Loại công việc | Đã xác nhận | Khóa |
| Màu sắc | Không sửa tay (tự tính hoặc tự lấy) | - |
| Trạng thái | Luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | Khóa |
| Công ty | Không sửa tay | - |

Chi tiết thêm/xóa:
*   Thêm: Chưa xác định [?]
*   Xóa: Hệ thống kiểm tra trạng thái nhật ký công việc. Người dùng không thể thay đổi nhật ký công việc đã được xác nhận bởi nhật ký công việc.

Xóa chứng từ:
*   Hệ thống thực hiện kiểm tra và thực hiện xóa dựa trên các điều kiện sau:
    *   Kiểm tra đồng bộ phiếu lương.
    *   Tính toán lại các phiếu lương đang ở trạng thái Nháp.
    *   Đánh dấu các bản ghi cần tính toán lại sau khi xóa.
    *   Kiểm tra các ràng buộc liên quan đến làm thêm giờ và điểm danh trước khi thực hiện xóa.

> **Lưu ý:** Việc xóa hoặc thay đổi trạng thái sang Đã hủy có thể bị chặn nếu có dữ liệu liên quan đến làm thêm giờ hoặc điểm danh chưa được xử lý.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo
Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

Work Entry
- Vị trí mở: không có
- Người xem: không có
- Tham số lọc: không có
- Nguồn dữ liệu và điều kiện chọn dòng: không có
- Định dạng: không có
- Khổ giấy: không có
- In nhiều bản ghi: không có
- Ngôn ngữ in: không có
- Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer: Manage all employees | có | có | có | - |
| Settings | có | có | có | có |
| user | có | - | - | - |
| Administrator | có | có | có | có |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm **Người dùng hệ thống** có quyền đầy đủ trên mọi bản ghi, trong khi **Người dùng nhân sự** có quyền xem, tạo và chỉnh sửa bản ghi. **Người dùng cơ bản** chỉ có quyền xem bản ghi của chính mình hoặc cấp dưới trực tiếp.

Quy tắc lọc bản ghi áp dụng cho mọi người và đảm bảo dữ liệu chỉ hiển thị theo công ty đang chọn. Đối với các nhóm cụ thể, quy tắc lọc chỉ cần thỏa mãn một trong các điều kiện của nhóm đó. Hệ thống ẩn các trường, nút và menu không thuộc quyền hạn của nhóm người dùng.

Các chức năng hệ thống như kiểm tra lỗi, thiết lập hợp đồng hiện tại, từ chối đơn nghỉ và đánh dấu tính toán lại được thực hiện vượt phân quyền.

> **Lưu ý:** Các quyền hạn cụ thể của từng vai trò khác ngoài các nhóm trên chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_work_entry.md](../../_tech/HCM/hr_work_entry.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
