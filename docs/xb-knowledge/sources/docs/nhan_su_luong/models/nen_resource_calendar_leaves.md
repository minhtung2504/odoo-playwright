---
title: Chi tiết nguồn lực nghỉ
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: resource.calendar.leaves
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Chi tiết nguồn lực nghỉ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chi tiết nguồn lực nghỉ
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới chi tiết nguồn lực nghỉ, lưu và xác nhận thông tin, xem chi tiết và quản lý dữ liệu nguồn lực nghỉ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Tạo mới tự động chuẩn bị giá trị ngày bắt đầu và ngày kết thúc dựa trên múi giờ của lịch, tạo mới bản ghi Chi tiết nguồn lực nghỉ, tính toán lại các phiếu nghỉ, cập nhật thời gian làm thêm giờ cho các bản ghi chấm công bị ảnh hưởng, tính toán lại các ca làm việc bị ảnh diện trong giai đoạn nghỉ, cập nhật trạng thái kiểm tra đăng nhập và đăng xuất hợp lệ cho các bản ghi chấm công bị ảnh hưởng.
- [Chặn chính](#quy-tắc-chặn): Lưu khi có thông báo lỗi nếu ngày bắt đầu sau ngày kết thúc hoặc nếu có sự trùng lặp ngày nghỉ lễ cho cùng một khung giờ làm việc.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tự động tạo bản ghi Công trong phân hệ Nhân sự khi có sự thay đổi hoặc hành động liên quan đến Chi tiết nguồn lực nghỉ.

## Hỏi đáp nhanh

#### Chi tiết nguồn lực nghỉ: Tại sao không thể lưu khi có sự trùng lặp ngày nghỉ?
Cách hỏi khác: Lỗi trùng lặp ngày nghỉ; Tại sao không lưu được khi trùng giờ làm việc?
Hệ thống báo lỗi khi hai ngày nghỉ công cộng trùng lặp nhau cho cùng một khung giờ làm việc. Xem mục Quy tắc chặn.

#### Chi tiết nguồn lực nghỉ: Hệ thống làm gì khi nhấn nút tạo mới?
Cách hỏi khác: Nút tạo mới có tác dụng gì?; Các bước xử lý khi tạo mới là gì?
Hệ thống chuẩn bị giá trị ngày bắt đầu và ngày kết thúc dựa trên múi giờ của lịch, tạo mới bản ghi Chi tiết nguồn lực nghỉ và tính toán lại các phiếu nghỉ dựa trên phạm vi thời gian mới. Hệ thống cập nhật thời gian làm thêm giờ, tính toán lại các ca làm việc và cập nhật trạng thái kiểm tra đăng nhập/đăng xuất cho các bản ghi chấm công bị ảnh hưởng. Xem mục Nút bấm và chức năng.

#### Chi tiết nguồn lực nghỉ: Tại sao trường Ngày nghỉ lễ và Thời gian làm việc bị khóa?
Cách hỏi khác: Tại sao không sửa được ngày nghỉ lễ?; Tại sao không sửa được thời gian làm việc?
Các trường này bị khóa khi có Tài nguyên. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết nguồn lực nghỉ: Hệ thống xử lý thế nào khi xóa một bản ghi?
Cách hỏi khác: Xóa bản ghi sẽ ảnh hưởng gì?; Các hành động sau khi xóa là gì?
Hệ thống cập nhật giờ làm thêm của nhân viên dựa trên ngày làm việc, đánh giá lại các đơn nghỉ, tính toán lại việc điểm danh hợp lệ, tính toán lại các ca làm việc bị ảnh hưởng và tạo lại các mục công việc nếu có sự thay đổi về thời gian nghỉ toàn cầu. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết nguồn lực nghỉ: Làm thế nào để xử lý khi hệ thống báo lỗi không thể xóa nguồn lực nghỉ vì đang liên quan đến phiếu lương?
Cách hỏi khác: Lỗi không thể xóa nguồn lực nghỉ; Cách xử lý khi báo lỗi liên quan đến payslip?
Chưa xác định [?]. Xem mục Quy tắc chặn.

#### Chi tiết nguồn lực nghỉ: Khi lưu chứng từ, hệ thống tự cập nhật những trường nào?
Cách hỏi khác: Lưu chứng từ thì trường nào tự cập nhật; Các trường nào tự động cập nhật khi lưu?
Khi lưu, hệ thống tự cập nhật các trường Công ty, Giờ làm việc và Ngày kết thúc. Xem mục Giá trị tự động điền.

#### Chi tiết nguồn lực nghỉ: Hệ thống có cho phép sửa đổi Ngày nghỉ lễ và Thời gian làm việc không?
Cách hỏi khác: Có thể sửa Ngày nghỉ lễ không; Có thể chỉnh sửa Thời gian làm việc không?
Không thể chỉnh sửa Ngày nghỉ lễ và Thời gian làm việc khi có Tài nguyên. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết nguồn lực nghỉ: Khi xóa chứng từ, hệ thống thực hiện những hành động gì?
Cách hỏi khác: Xóa chứng từ thì hệ thống làm gì; Các tác động khi xóa chứng từ là gì?
Hệ thống cập nhật giờ làm thêm của nhân viên, đánh giá lại các đơn nghỉ, tính toán lại việc điểm danh hợp lệ, tính toán lại các ca làm việc bị ảnh hưởng và tạo lại các mục công việc. Xem mục Sửa và xóa theo trạng thái.

#### Hệ thống có liên kết với phân hệ nào khi thay đổi Chi tiết nguồn lực nghỉ?
Cách hỏi khác: Có liên kết với phân hệ nào không; Thay đổi dữ liệu này có ảnh hưởng đến phân hệ nào?
Hệ thống tự động tạo bản ghi Công trong phân hệ Nhân sự khi có sự thay đổi hoặc hành động liên quan đến Chi tiết nguồn lực nghỉ. Xem mục Liên kết phân hệ khác.

#### Chi tiết nguồn lực nghỉ: Ai có quyền thực hiện các thao tác với bản ghi nghỉ phép?
Cách hỏi khác: Ai được quyền xem và sửa bản ghi nghỉ phép; Quyền hạn của các vai trò đối với bản ghi nghỉ phép?
Vai trò Người dùng, Quản trị viên hệ thống và Người dùng nghỉ phép có quyền đọc, tạo, sửa và xóa bản ghi nghỉ phép. Vai trò Quản trị viên có quyền đọc bản ghi nghỉ phép. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở menu tại đường dẫn: Time Off ‣ Configuration ‣ Public Holidays.

Các danh mục cần khai báo trước gồm:
- Công ty
- Giờ làm việc
- Tài nguyên
- Đơn nghỉ phép
- Loại công việc
- Ngày lễ

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới chi tiết nguồn lực nghỉ.
2. Lưu và xác nhận thông tin.
3. Xem chi tiết và quản lý dữ liệu nguồn lực nghỉ.

## Hướng dẫn thao tác

1. Truy cập menu Public Holidays.
2. Nhấn nút tạo mới để tạo Chi tiết nguồn lực nghỉ.
3. Nhập thông tin vào các trường bắt buộc:
    - Ngày bắt đầu
    - Ngày kết thúc
4. Lưu chứng từ.
Kết quả: Hệ thống tạo mới bản ghi Chi tiết nguồn lực nghỉ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới Chi tiết nguồn lực nghỉ

Người dùng tạo mới bản ghi Chi tiết nguồn lực nghỉ để cập nhật thông tin nghỉ của nhân viên.

1. Người dùng nhập thông tin vào bản ghi Chi tiết nguồn lực nghỉ.
2. Hệ thống tự động chuẩn bị giá trị ngày bắt đầu và ngày kết thúc dựa trên múi giờ của lịch nếu khác múi giờ của người dùng [Code].
3. Hệ thống tạo mới bản ghi Chi tiết nguồn lực nghỉ ở trạng thái chưa xác định [?].
4. Hệ thống tính toán lại các phiếu nghỉ dựa trên phạm vi thời gian mới được tạo [Code].
5. Hệ thống cập nhật thời gian làm thêm giờ cho các bản ghi chấm công bị ảnh hưởng [Code].
6. Hệ thống tính toán lại các ca làm việc bị ảnh hưởng trong giai đoạn nghỉ [Code].
7. Hệ thống cập nhật trạng thái kiểm tra đăng nhập và đăng xuất hợp lệ cho các bản ghi chấm công bị ảnh hưởng [Code].
8. Hệ thống cập nhật trạng thái cho các bản ghi nghỉ (trạng thái bản thảo), tính toán lại số ngày nghỉ và hiển thị thời lượng.
9. Hệ thống gửi thông báo cho người dùng nếu có sự thay đổi về số ngày nghỉ [Code].
10. Hệ thống tự động tạo bản ghi Công.

Số liệu minh họa:
- Ngày bắt đầu: 01/01/2024
- Ngày kết thúc: 05/01/2024
- Số ngày nghỉ: 5 ngày (số liệu minh họa)

Bút toán:
- Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.
- Các bút toán hoặc phiếu kho liên quan chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Lý do | Reason | Ghi lại lý do của yêu cầu. | Chuẩn Odoo |
| Công ty | Company | Xác định công ty quản lý. | Chuẩn Odoo |
| Giờ làm việc | Working Hours | Chọn khung giờ làm việc. | Chuẩn Odoo |
| Ngày bắt đầu | Start Date | Chọn ngày bắt đầu. | Chuẩn Odoo |
| Ngày kết thúc | End Date | Chọn ngày kết thúc. | Chuẩn Odoo |
| Tài nguyên | Resource | Chọn tài nguyên hoặc nhân sự. | Chuẩn Odoo |
| Ngày nghỉ lễ | Holiday | Đánh dấu là ngày nghỉ lễ. | Tùy chỉnh Xboss |
| Thời gian làm việc | Working Period? | Xác nhận thời gian làm việc. | Tùy chỉnh Xboss |
| Đơn nghỉ phép | Time Off Request | Chọn đơn nghỉ phép. | Chuẩn Odoo |
| Loại công việc | Work Entry Type | Chọn loại công việc. | Chuẩn Odoo |
| Ngày lễ | Public Holiday | Chọn ngày lễ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Lý do | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Công ty | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Giờ làm việc (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Giờ làm việc | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; tự tính (có lưu) | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày kết thúc | Tự tính | tự tính từ Ngày bắt đầu (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Tài nguyên | Người dùng nhập | - | - | Luôn sửa được |
| Ngày nghỉ lễ | Người dùng nhập | - | - | Khóa khi Tài nguyên |
| Thời gian làm việc | Người dùng nhập | mặc định False | - | Khóa khi Tài nguyên |
| Đơn nghỉ phép | Người dùng nhập | - | - | Luôn sửa được |
| Loại công việc | Người dùng nhập | - | - | Luôn sửa được |
| Ngày lễ | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]; tự tính từ Giờ làm việc (có lưu)
- Loại thời gian: mặc định Ngày nghỉ
- Thời gian làm việc: mặc định False
- Giờ làm việc: mặc định theo màn hình hoặc nút mở chứng từ; tự tính (có lưu)

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty, Giờ làm việc, Ngày kết thúc

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống chuẩn bị giá trị ngày bắt đầu và ngày kết thúc dựa trên múi giờ của lịch (nếu khác múi giờ của người dùng) [Code]
  2. Hệ thống tạo mới bản ghi Chi tiết nguồn lực nghỉ
  3. Hệ thống tính toán lại các phiếu nghỉ dựa trên phạm vi thời gian mới được tạo [Code]
  4. Hệ thống cập nhật thời gian làm thêm giờ cho các bản ghi chấm công bị ảnh hưởng [Code]
  5. Hệ thống tính toán lại các ca làm việc bị ảnh diện trong giai đoạn nghỉ [Code]
  6. Hệ thống cập nhật trạng thái kiểm tra đăng nhập và đăng xuất hợp lệ cho các bản ghi chấm công bị ảnh hưởng [Code]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh bản ghi Chi tiết nguồn lực nghỉ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật trạng thái cho các bản ghi nghỉ (trạng thái bản thảo), tính toán lại số ngày nghỉ và hiển thị thời lượng, gửi thông báo cho người dùng nếu có sự thay đổi về số ngày nghỉ [Code]
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "Could not remove the resource leave related to the time off '%s' while it is still referred by the payslip '%s'. Please cancel the payslip first." | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc | "The start date of the time off must be earlier than the end date." | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc, Giờ làm việc | "Two public holidays cannot overlap each other for the same working hours." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày nghỉ lễ | Khóa khi Tài nguyên | Không thể chỉnh sửa |
| Thời gian làm việc | Khóa khi Tài nguyên | Không thể chỉnh sửa |

Chi tiết thay đổi:
*   Thêm mới: Hệ thống cho phép thêm mới chứng từ khi chưa có sự trùng lặp về ngày nghỉ lễ cho cùng một khung giờ làm việc.
*   Xóa: Hệ thống cho phép xóa chứng từ. Khi xóa, hệ thống thực hiện các hành động sau:
    *   Cập nhật giờ làm thêm của nhân viên dựa trên ngày làm việc của nhân viên.
    *   Đánh giá lại các đơn nghỉ dựa trên từ điển miền thời gian.
    *   Tính toán lại việc điểm danh hợp lệ của các bản ghi chấm công bị ảnh hưởng.
    *   Tính toán lại các ca làm việc bị ảnh hưởng trong giai đoạn nghỉ phép.
    *   Tạo lại các mục công việc nếu có sự thay đổi về thời gian nghỉ toàn cầu.

> **Lưu ý:** Việc cập nhật thời gian nghỉ toàn cầu có thể không thực hiện ngay lập tức nếu gặp lỗi vì đây là tác vụ chạy định kỳ, hệ thống sẽ chạy lại thủ công khi tính lương.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện tạo mới bản ghi trong phân hệ Nhân sự khi có sự thay đổi hoặc hành động liên quan đến Chi tiết nguồn lực nghỉ.

Chi tiết nguồn lực nghỉ
Khi tạo hoặc cập nhật bản ghi, hệ thống tự động tạo bản ghi Công.

> **Lưu ý:** Các bút toán hoặc phiếu kho liên quan chưa được xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| Settings | có | có | có | có |
| Officer: Manage all requests | có | có | có | có |

Hệ thống áp dụng quy tắc lọc bản ghi để đảm bảo người dùng chỉ thấy dữ liệu thuộc quyền hạn của mình. Quy tắc lọc này áp dụng cho mọi người dùng trong hệ thống. Đối với môi trường đa công ty, hệ thống kiểm tra trường Công ty trên bản ghi và chỉ hiển thị dữ liệu thuộc các công ty đang chọn.

Quyền truy cập được gộp từ quyền của nhóm và quyền của model. Quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu sẽ bị ẩn nếu nhóm người dùng không có quyền truy cập.

Hệ thống hỗ trợ các chức năng vượt phân quyền để thực hiện các tác vụ quản trị như tạo, sửa, xóa và tính toán lại dữ liệu.

Vai trò Người dùng có quyền đọc, tạo, sửa và xóa bản ghi nghỉ phép [Code].
Vai trò Quản trị viên hệ thống có quyền đọc, tạo, sửa và xóa bản ghi nghỉ phép [Code].
Vai trò Người dùng nghỉ phép có quyền đọc, tạo, sửa và xóa bản ghi nghỉ phép [Code].
Vai trò Quản trị viên có quyền đọc bản ghi nghỉ phép [Code].
Vai trò Người dùng nghỉ phép có quyền truy cập bản ghi nghỉ phép [Code].

> **Lưu ý:** Các quy tắc lọc bản ghi cho người dùng và người quản lý nghỉ phép hiện tại đều cho phép truy cập toàn bộ dữ liệu vì điều kiện lọc là luôn đúng.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-051 | Hệ thống thực hiện chuyển đổi múi giờ cho các sự kiện lịch lịch sự, ngày lễ công cộng và sự kiện lịch trình trình bày riêng biệt để giữ nguyên thời gian hiển thị trên đồng hồ (wall time) khi di chuyển giữa các múi giờ khác nhau. | Việc bỏ qua logic chuẩn của Odoo là có chủ đích để đáp ứng yêu cầu nghiệp vụ đặc thù của lịch trình. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn để đáp ứng yêu cầu nghiệp vụ. |
| HT-NS-052 | Hệ thống sử dụng quyền hệ thống để tính toán lại trạng thái kiểm tra vào/ra cho các bản ghi chấm công liên quan đến đơn xin nghỉ phép. | Việc sử dụng quyền hệ thống đảm bảo tính toán chính xác cho các chóng công bị hạn chế quyền truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-053 | Hệ thống sử dụng quyền hệ thống để truy cập dữ liệu chấm công của nhân viên khi cập nhật thông tin đơn xin nghỉ phép. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể cập nhật trạng thái chấm công hợp lệ khi dữ liệu nghỉ phép thay đổi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để xử lý nghiệp vụ cụ thể. |
| HT-NS-054 | Hệ thống sử dụng quyền hệ thống để cập nhật lại các bản ghi công việc khi có sự thay đổi về thời gian nghỉ phép chung, vì việc cập nhật này là tác vụ chạy định kỳ và không phải hành động của người dùng. | Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo dữ liệu công việc được đồng bộ hóa với lịch nghỉ phép chung. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-055 | Hệ thống tính toán lại giá trị kiểm tra giờ vào và giờ ra của bản ghi Attendance khi xóa bản ghi ResourceCalendarLeaves. Hệ thống sử dụng quyền hệ thống để cập nhật dữ liệu. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/resource_calendar_leaves.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để tính toán lại toàn bộ dữ liệu liên quan. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/resource_calendar_leaves.md](../../_tech/nhan_su_luong/resource_calendar_leaves.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
