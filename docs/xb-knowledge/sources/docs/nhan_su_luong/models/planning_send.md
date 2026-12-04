---
title: Gửi kế hoạch
linh_vuc: -
loai: wizard
model: planning.send
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Gửi kế hoạch

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Gửi kế hoạch: Bấm nút Save & Send Schedule hệ thống làm gì?
Cách hỏi khác: Nút Save & Send Schedule dùng để làm gì?; Khi nhấn Save & Send Schedule hệ thống xử lý thế nào?
Hệ thống xác định danh sách ca làm việc cần gửi dựa trên trường Bao gồm người chưa được phân công và kiểm tra danh sách này. Hệ thống tạo mới bản ghi kế hoạch với các thông tin Ngày bắt đầu, Ngày kết thúc và Bao gồm người chưa được phân công. Hệ thống thực hiện gửi kế hoạch cho danh sách nhân viên đã xác định với nội dung từ trường Ghi chú. Trạng thái sẽ đổi thành Đã gửi và hệ thống gửi email cho nhân viên.
Xem mục Save & Send Schedule

#### Gửi kế hoạch: Tại sao hệ thống báo lỗi khi nhấn nút Publish & Send?
Cách hỏi khác: Tại sao không gửi được kế hoạch?; Hệ thống báo lỗi gì khi gửi?
Hệ thống hiển thị thông báo lỗi nếu không có ca làm việc nào cần gửi hoặc nếu có nhân viên không có địa chỉ email. Thông báo lỗi cụ thể là "The shifts have already been published, or there are no shifts to publish." hoặc "No Email Address For Some Employees".
Xem mục Publish & Send

#### Gửi kế hoạch: Hệ thống xác định danh sách nhân viên cần gửi dựa trên điều kiện nào?
Cách hỏi khác: Làm sao hệ thống biết gửi cho những ai?; Điều kiện chọn nhân viên là gì?
Hệ thống xác định dựa trên danh sách nhân viên được chọn và các ca làm việc được xác định. Nhân viên thuộc danh sách được chọn và có trong các ca làm việc được xác định sẽ được gửi. Ngoài ra, nhân viên thuộc danh sách được chọn và không có trong các ca làm việc được xác định nhưng có trong các ca làm việc còn trống (không có nhân viên và chưa trôi qua) nếu có vai trò phù hợp với vai trò của ca làm việc sẽ được gửi.
Xem mục Gửi kế hoạch

#### Gửi kế hoạch: Hệ thống xác định ca làm việc dựa trên lựa chọn Bao gồm chưa phân công như thế nào?
Cách hỏi khác: Chọn Bao gồm chưa phân công thì hệ thống lấy ca nào?; Nếu không chọn thì sao?
Nếu Bao gồm chưa phân công được chọn, hệ thống xác định các ca làm việc không có nhân viên hoặc nhân viên thuộc danh sách nhân viên được chọn. Nếu Bao gồm chưa phân công không được chọn, hệ thống chỉ xác định các ca làm việc có nhân viên thuộc danh sách nhân viên được chọn.
Xem mục Gửi kế hoạch

#### Làm thế nào để hủy bỏ thao tác gửi kế hoạch?
Cách hỏi khác: Muốn hủy bỏ thì làm thế nào?; Cách hủy bỏ thao tác?
Nhấn nút Discard để hủy bỏ.
Xem mục Các bước chính của chức năng

#### Gửi kế hoạch: Khi nhấn nút Publish & Send, hệ thống lấy thông tin nào để tạo kế hoạch?
Cách hỏi khác: Các thông tin nào được tự động điền khi nhấn Publish & Send?; Publish & Send lấy dữ liệu từ đâu?
Ngày bắt đầu, Ngày kết thúc và Bao gồm nhân viên chưa được phân công được lấy từ Gửi kế hoạch.
Xem mục Nút bấm và chức năng.

#### Khi gửi kế hoạch, hệ thống có tạo bản ghi nào khác không?
Cách hỏi khác: Gửi kế hoạch có liên quan đến phân hệ nào khác không?; Gửi kế hoạch có tạo bản ghi nào khác không?
Khi thực hiện gửi kế hoạch, hệ thống tạo mới một bản ghi trong Lịch trình.
Xem mục Liên kết phân hệ khác.

#### Gửi kế hoạch: Ai có quyền thực hiện các tác vụ lập kế hoạch?
Cách hỏi khác: Ai được phép lập kế hoạch?; Ai có quyền xem và chỉnh sửa kế hoạch?
Người dùng thuộc nhóm Quản lý lập kế hoạch có quyền xem, tạo và chỉnh sửa bản ghi nhưng không có quyền xóa.
Xem mục Phân quyền.

#### Hệ thống xác định danh sách nhân viên gửi kế hoạch dựa trên điều kiện nào?
Cách hỏi khác: Làm thế nào để hệ thống chọn nhân viên gửi kế hoạch?; Điều kiện chọn nhân viên là gì?
Hệ thống xác định danh sách nhân viên dựa trên các điều kiện: Nhân viên thuộc danh sách nhân viên được chọn và có trong các ca làm việc được xác định; Nhân viên thuộc danh sách nhân viên được chọn và không có trong các ca làm việc được xác định nhưng có trong các ca làm việc còn trống (không có nhân viên và chưa trôi qua) nếu nhân viên đó có vai trò phù hợp với vai trò của ca làm việc.
Xem mục Liên kết phân hệ khác.

#### Gửi kế hoạch: Hệ thống hiển thị thông báo gì nếu không có ca làm việc nào để gửi?
Cách hỏi khác: Có thông báo gì khi không có ca làm việc nào?; Nếu không có ca làm việc thì sao?
Hệ thống hiển thị thông báo "The shifts have already been published, or there are no shifts to publish."
Xem mục Nút bấm và chức năng.

#### Gửi kế hoạch: Khi nhấn nút Publish & Send, hệ thống có kiểm tra điều kiện gì về email không?
Cách hỏi khác: Hệ thống có kiểm tra email không?; Publish & Send có yêu cầu email không?
Hệ thống kiểm tra danh sách nhân viên không có địa chỉ email. Nếu có nhân viên không có địa chỉ email, hệ thống hiển thị cửa sổ thông báo "No Email Address For Some Employees".
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

không có.

## Quy trình

Chứng từ không có trường trạng thái.

### Các bước chính của chức năng

1. Tạo và lưu kế hoạch.
2. Nhấn nút Publish & Send để gửi kế hoạch.
3. Nhấn nút Save & Send Schedule để lưu và gửi lịch trình.
4. Nhấn nút Discard để hủy bỏ.

## Hướng dẫn thao tác

1. Chọn nút Publish & Send để gửi kế hoạch.
2. Chọn nút Save & Send Schedule để lưu và gửi lịch trình.
3. Chọn nút Discard để hủy bỏ.

Kết quả sau khi thực hiện:
- Hệ thống thực hiện gửi kế hoạch hoặc lịch trình tùy theo nút được chọn.
- Hệ thống hủy bỏ thao tác nếu chọn nút Discard.

Các trường bắt buộc nhập:
- Giai đoạn
- Ngày dừng

## Kịch bản minh họa

Mức tin cậy: [Code]

### Gửi kế hoạch với nhân viên đã được phân công

Kịch bản này mô tả việc gửi kế hoạch cho các nhân viên đã có trong danh sách nhân viên được chọn khi không bao gồm những người chưa được phân công.

1. Người dùng tạo và lưu bản ghi Gửi kế hoạch với các thông tin sau (số liệu minh họa):
   - Ngày bắt đầu: 01/01/2024
   - Ngày kết thúc: 05/01/2024
   - Bao gồm nhân viên chưa được phân công: Không chọn
   - Danh sách nhân viên được chọn: Nhân viên A
   - Ghi chú: Nội dung thông báo cho nhân viên A
2. Người dùng nhấn nút Publish & Send.
3. Hệ thống kiểm tra danh sách nhân viên không có địa chỉ email.
4. Hệ thống xác định danh sách ca làm việc cần gửi vì tùy chọn Bao gồm nhân viên chưa được phân công là Không chọn.
5. Hệ thống kiểm tra danh sách ca làm việc cần gửi.
6. Hệ thống tạo mới bản ghi kế hoạch với các thông tin:
   - Ngày bắt đầu: 01/01/2024
   - Ngày kết thúc: 05/01/2024
   - Bao gồm nhân viên chưa được phân công: Không chọn
7. Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.
8. Hệ thống sinh bản ghi kế hoạch mới ở trạng thái chưa xác định [?].

### Gửi kế hoạch bao gồm cả người chưa được phân công

Kịch bản này mô tả việc gửi kế hoạch cho cả nhân viên đã được phân công và các ca làm việc còn trống khi tùy chọn Bao gồm người chưa được phân công được chọn.

1. Người dùng tạo và lưu bản ghi Gửi kế hoạch với các thông tin sau (số liệu minh họa):
   - Ngày bắt đầu: 01/01/2024
   - Ngày kết thúc: 05/01/2024
   - Bao gồm người chưa được phân công: Chọn
   - Danh sách nhân viên được chọn: Nhân viên B
   - Ghi chú: Nội dung thông báo cho nhân viên B
2. Người dùng nhấn nút Save & Send Schedule.
3. Hệ thống xác định danh sách ca làm việc cần gửi vì tùy chọn Bao gồm người chưa được phân công là Chọn.
4. Hệ thống kiểm tra danh sách ca làm việc cần gửi.
5. Hệ thống xác định danh sách nhân viên cần gửi:
   - Nhân viên B nằm trong danh sách nhân viên của các ca làm việc cần gửi.
   - Nhân viên B không nằm trong danh sách nhân viên của các ca làm việc cần gửi nhưng có trong các ca làm việc còn trống (không có nhân viên và chưa qua thời điểm hiện tại) và có vai trò phù hợp với vai trò của ca làm việc.
6. Hệ thống tạo mới bản ghi kế hoạch với các thông tin:
   - Ngày bắt đầu: 01/01/2024
   - Ngày kết thúc: 05/01/2024
   - Bao gồm người chưa được phân công: Chọn
7. Hệ thống thực hiện gửi kế hoạch cho danh sách nhân viên đã xác định với nội dung từ trường Ghi chú.
8. Hệ thống đổi trạng thái thành Đã gửi.
9. Hệ thống sinh bản ghi kế hoạch mới.
10. Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.
11. Hệ thống gửi email cho nhân viên và hiển thị thông báo thành công.

> **Lưu ý:** Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh từ hành động này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giai đoạn | Period | Xác định thời điểm bắt đầu của giai đoạn. | Tùy chỉnh Xboss |
| Ngày dừng | Stop Date | Xác định thời điểm kết thúc của giai đoạn. | Tùy chỉnh Xboss |
| Bao gồm các ca mở | Include Open Shifts | Chọn có bao gồm các ca làm việc chưa được phân bổ. | Tùy chỉnh Xboss |
| Thông điệp ngoài | Extra Message | Nội dung thông điệp bổ sung trong email gửi cho nhân viên. | Tùy chỉnh Xboss |
| Nhân viên | Resources | Danh sách nhân viên nhận kế hoạch làm việc qua email. | Tùy chỉnh Xboss |
| Chỗ | Slot Ids | Danh sách các chỗ làm việc được chọn. | Tùy chỉnh Xboss |
| Nhân viên không có email | Employees without email | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giai đoạn | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày dừng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Bao gồm các ca mở | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Thông điệp ngoài | Người dùng nhập | - | - | Luôn sửa được |
| Nhân viên | Tự tính | tự điền lúc tạo mới; tự tính từ Giai đoạn, Ngày dừng (có lưu) | - | Luôn sửa được |
| Chỗ | Tự tính | tự tính từ Giai đoạn, Ngày dừng (có lưu) | - | Luôn sửa được |
| Nhân viên không có email | Tự tính | tự tính từ Nhân viên | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Bao gồm các ca mở: mặc định True
- Nhân viên: tự điền lúc tạo mới; tự tính từ Giai đoạn, Ngày dừng (có lưu)

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Nhân viên, Chỗ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Publish & Send | luôn hiện | - | Tùy chỉnh Xboss | có |
| Discard | luôn hiện | - | - | có |
| Save & Send Schedule | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Save & Send Schedule
- Kích hoạt: nút Save & Send Schedule trên Gửi kế hoạch
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Xác định danh sách ca làm việc cần gửi dựa trên trường Bao gồm người chưa được phân công:
     - Nếu chọn Bao gồm người chưa được phân công: lấy các ca làm việc không có nhân viên hoặc có nhân viên thuộc danh sách nhân viên được chọn.
     - Nếu không chọn Bao gồm người chưa được phân công: lấy các ca làm việc có nhân viên thuộc danh sách nhân viên được chọn.
  2. Kiểm tra danh sách ca làm việc cần gửi:
     - Nếu không có ca làm việc nào để gửi, hệ thống hiển thị thông báo "The shifts have already been published, or there are no shifts to publish."
  3. Tạo mới bản ghi kế hoạch với các thông tin:
     - Ngày bắt đầu: lấy từ Ngày bắt đầu
     - Ngày kết thúc: lấy từ Ngày kết thúc
     - Bao gồm người chưa được phân công: lấy từ Bao gồm người chưa được phân công
  4. Xác định danh sách nhân viên cần gửi:
     - Duyệt qua danh sách nhân viên được chọn:
       - Nếu nhân viên nằm trong danh sách nhân viên của các ca làm việc cần gửi, thêm vào danh sách gửi.
       - Nếu không, kiểm tra các ca làm việc còn trống (không có nhân viên và chưa qua thời điểm hiện tại): nếu ca làm việc có vai trò thuộc vai trò của nhân viên đó, thêm vào danh sách gửi.
  5. Thực hiện gửi kế hoạch cho danh sách nhân viên đã xác định với nội dung từ trường Ghi chú.
- Dữ liệu tự lấy: Ngày bắt đầu, Ngày kết thúc, Bao gồm người chưa được phân công lấy từ các trường tương ứng trên Gửi kế hoạch; Ghi chú lấy từ trường Ghi chú
- Kết quả: trạng thái đổi thành Đã gửi; sinh bản ghi kế hoạch mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email cho nhân viên (không gửi nếu nhân viên không có email công việc); ghi thông báo thành công "The schedule was successfully sent to your employees."
- Hoàn tác: không hoàn tác được

#### Publish & Send
- Kích hoạt: nút Publish & Send trên Gửi kế hoạch
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra danh sách nhân viên không có địa chỉ email. Nếu có nhân viên không có địa chỉ email, hệ thống hiển thị cửa sổ thông báo "No Email Address For Some Employees".
  2. Hệ thống xác định danh sách ca làm việc cần gửi dựa trên trường Bao gồm nhân viên chưa được phân công:
    - Nếu chọn Bao gồm nhân viên chưa được phân công: lấy các ca làm việc không có nhân viên hoặc nhân viên thuộc danh sách nhân viên được chọn.
    - Nếu không chọn Bao gồm nhân viên chưa được phân công: lấy các ca làm việc có nhân viên thuộc danh sách nhân viên được chọn.
  3. Nếu không có ca làm việc nào cần gửi, hệ thống hiển thị thông báo "The shifts have already been published, or there are no shifts to publish."
  4. Hệ thống tạo mới kế hoạch với các thông tin: Ngày bắt đầu, Ngày kết thúc, Bao gồm nhân viên chưa được phân công.
- Dữ liệu tự lấy: Ngày bắt đầu, Ngày kết thúc, Bao gồm nhân viên chưa được phân công lấy từ Gửi kế hoạch
- Kết quả: sinh kế hoạch ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Gửi kế hoạch

Khi thực hiện gửi kế hoạch, hệ thống tạo mới một bản ghi trong Lịch trình.

Hệ thống kiểm tra điều kiện dựa trên lựa chọn Bao gồm chưa phân công:
- Nếu Bao gồm chưa phân công được chọn, hệ thống xác định các ca làm việc không có nhân viên hoặc nhân viên thuộc danh sách nhân viên được chọn.
- Nếu Bao gồm chưa phân công không được chọn, hệ thống chỉ xác định các ca làm việc có nhân viên thuộc danh sách nhân viên được chọn.

Nếu không có ca làm việc nào được xác định để gửi, hệ thống hiển thị thông báo lỗi: "Các ca làm việc đã được công bố, hoặc không có ca làm việc nào để công bố."

Hệ thống tạo bản ghi Lịch trình với các thông tin sau:
- Thời gian bắt đầu: lấy từ trường Thời gian bắt đầu.
- Thời gian kết thúc: lấy từ trường Thời gian kết thúc.
- Bao gồm chưa phân công: lấy từ trường Bao gồm chưa phân công.

Hệ thống xác định danh sách nhân viên cần gửi dựa trên các điều kiện:
- Nhân viên thuộc danh sách nhân viên được chọn và có trong các ca làm việc được xác định.
- Nhân viên thuộc danh sách nhân viên được chọn và không có trong các ca làm việc được xác định nhưng có trong các ca làm việc còn trống (không có nhân viên và chưa trôi qua) nếu nhân viên đó có vai trò phù hợp với vai trò của ca làm việc.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh từ hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý lập kế hoạch có quyền xem, tạo và chỉnh sửa bản ghi nhưng không có quyền xóa.

Quyền truy cập được gộp từ quyền của nhóm và các nhóm kế thừa. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Vì mẫu dữ liệu không có trường Công ty và không có quy tắc lọc theo công ty, người dùng có thể thấy dữ liệu của tất cả các công ty. Các trường, nút và menu không bị ẩn theo nhóm.

Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền. Vai trò Quản lý lập kế hoạch có thể thực hiện các tác vụ liên quan đến lập kế hoạch [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/planning_send.md](../../_tech/nhan_su_luong/planning_send.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
