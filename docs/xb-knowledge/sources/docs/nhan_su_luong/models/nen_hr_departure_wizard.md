---
title: Departure Wizard
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.departure.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Departure Wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống ghi nhận thông tin nghỉ việc của nhân viên.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện thao tác trên Departure Wizard và nhấn nút Apply để cập nhật thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Apply cập nhật lý do nghỉ việc, ngày khỏi hành và thực hiện các hành vi đăng ký rời đi chuẩn của hệ thống.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi người dùng không tồn tại, thuộc nhiều công ty hoặc ngày khỏi hành trước ngày bắt đầu hợp đồng.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Departure Wizard: Tại sao không thể bấm nút Apply khi chọn một người dùng không tồn tại?
Cách hỏi khác: Lỗi User not found khi bấm Apply là gì?; Tại sao báo User not found?
Hệ thống báo lỗi "User not found" vì người dùng được chọn không tồn tại. Xem mục Quy tắc chặn.

#### Departure Wizard: Tại sao hệ thống báo lỗi khi chọn người dùng thuộc nhiều công ty?
Cách hỏi khác: Lỗi The user is used for multiple companies là gì?; Tại sao không cho lưu trữ người dùng thuộc nhiều công ty?
Hệ thống báo lỗi "The user %s is used for multiple companies and cannot be archived this way. Please proceed manually." vì người dùng đang hoạt động và thuộc nhiều công ty. Xem mục Quy tắc chặn.

#### Departure Wizard: Tại sao hệ thống báo lỗi về ngày khỏi hành?
Cách hỏi khác: Lỗi Departure date can't be earlier than the start date of current contract là gì?; Tại sao không cho nhập ngày khỏi hành trước ngày bắt đầu hợp đồng?
Hệ thống báo lỗi "Departure date can't be earlier than the start date of current contract." khi ngày khỏi hành trước ngày bắt đầu của hợp đồng hiện tại. Xem mục Quy tắc chặn.

#### Departure Wizard: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Những trường nào được tự động điền?; Khi tạo mới có thông tin nào mặc định không?
Hệ thống mặc định điền Lý do nghỉ việc, Ngày khỏi hành, Nhân viên, Set Contract End Date, Hủy đơn nghỉ phép trong tương lai, Lưu trữ phân bổ của nhân viên, Hủy đánh giá trong tương lai, Các nhân viên và Lưu trữ người dùng. Xem mục Giá trị tự động điền.

#### Departure Wizard: Làm thế nào để cập nhật thông tin nghỉ việc cho nhân viên?
Cách hỏi khác: Các bước thực hiện thủ tục nghỉ việc?; Quy trình làm thủ tục nghỉ việc?
Người dùng chọn Nhân viên cần thực hiện thủ tục, nhập Lý do nghỉ việc, nhập Ngày khỏi hành và nhấn Apply. Hệ thống ghi nhận thông tin nghỉ việc của nhân viên. Xem mục Tạo mới.

#### Departure Wizard: Khi nhấn nút Apply, hệ thống sẽ cập nhật những thông tin gì?
Cách hỏi khác: Nút Apply có tác dụng gì?; Nhấn Apply thì hệ thống làm gì?
Hệ thống cập nhật lý do nghỉ việc, mô tả nghỉ việc và ngày khỏi hành cho nhân viên. Hệ thống thực hiện các hành động chuẩn như cập nhật trạng thái hợp đồng, xử lý nghỉ phép, phân bổ và đánh giá. Xem mục Nút bấm và chức năng.

#### Departure Wizard: Hệ thống có tự động điền lý do nghỉ việc không?
Cách hỏi khác: Lý do nghỉ việc mặc định là gì?; Trường Lý do nghỉ việc tự lấy từ đâu?
Hệ thống mặc định tính giá trị cho trường Lý do nghỉ việc lúc tạo mới. Xem mục Giá trị tự động điền.

#### Departure Wizard: Ai có quyền thực hiện các thao tác trên Departure Wizard?
Cách hỏi khác: Ai được phép bấm nút Apply?; Vai trò nào được quyền xử lý nghỉ việc?
Vai trò người dùng nhân sự có quyền xem, tạo và chỉnh sửa mẫu dữ liệu liên quan đến việc nghỉ việc. Các quyền khác của vai trò này chưa xác định [?]. Xem mục Phân quyền.

#### Departure Wizard: Hệ thống có gửi thông báo gì khi thực hiện hành động?
Cách hỏi khác: Có gửi email hay thông báo gì không?
Hệ thống gửi thông báo đẩy và email thông báo cho các người dùng trong danh sách nếu chọn Hủy đào tạo. Hệ thống gửi thông báo "Employee did not come to work" đến các người dùng được thông báo khi thực hiện đăng ký rời đi. Xem mục Nút bấm và chức năng.

#### Departure Wizard: Hệ thống xử lý thế nào nếu ngày khỏi hành trước ngày bắt đầu hợp đồng?
Cách hỏi khác: Lỗi gì xảy ra nếu chọn ngày nghỉ việc sai?; Ngày khỏi hành không được trước ngày bắt đầu hợp đồng thì sao?
Hệ thống báo lỗi "Departure date can't be earlier than the start date of current contract." Xem mục Quy tắc chặn.

#### Departure Wizard: Các trường nào được mặc định là True khi tạo mới?
Cách hỏi khác: Những gì mặc định được chọn là True?; Các giá trị mặc định là gì?
Các trường Hủy đơn nghỉ phép trong tương lai, Lưu trữ phân bổ của nhân viên, Hủy đánh giá trong tương lai và Lưu trữ người dùng mặc định là True. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.

Các danh mục cần khai báo trước:
- Lý do nghỉ việc
- Nhân viên
- Mẫu mail hủy kế hoạch nhận việc

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Trình tự thực hiện chức năng:
1. Người dùng thực hiện các thao tác trên Departure Wizard.
2. Nhấn nút Apply để cập nhật thông tin.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Apply** | - | Luôn |
| - | - | **Apply** | - | Không Các nhân viên |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn Nhân viên cần thực hiện thủ tục.
2. Nhập Lý do nghỉ việc.
3. Nhập Ngày khỏi hành.
4. Nhấn Apply.
Kết quả: Hệ thống ghi nhận thông tin nghỉ việc của nhân viên.

> **Lưu ý:** Nút **Apply** chỉ hiển thị khi đối tượng là Các nhân viên [?].

## Kịch bản minh họa

Người dùng thực hiện các bước sau trên Departure Wizard:

1. Chọn nhân viên cần xử lý từ danh sách nhân viên được chọn.
2. Chọn các tùy chọn xử lý như Lưu trữ người dùng, Đặt ngày kết thúc, Hủy nghỉ phép, Lưu trữ phân bổ, Hủy đánh giá, Hủy đào tạo.
3. Nhấn nút Apply.

Hệ thống thực hiện các bước xử lý sau:
- Cập nhật Lý do nghỉ việc, Mô tả nghỉ việc và Ngày khỏi hành cho nhân viên.
- Xác định người dùng liên kết với nhân viên. Nếu chọn Lưu trữ người dùng, hệ thống kiểm tra và chuyển trạng thái người dùng thành không hoạt động.
- Nếu chọn Đặt ngày kết thúc, hệ thống hủy các hợp đồng đang ở trạng thái Dự thảo, cập nhật ngày kết thúc cho hợp đồng hiện tại và chuyển trạng thái hợp đồng hiện tại sang Đóng nếu đang ở trạng thái Mở.
- Nếu chọn Hủy nghỉ phép, hệ thống từ chối các đơn nghỉ phép trong tương lai của nhân viên.
- Nếu chọn Lưu trữ phân bổ, hệ thống lưu trữ các phân bổ của nhân viên.
- Nếu chọn Hủy đánh giá, hệ thống hủy các đánh giá đang ở trạng thái Mới hoặc Đang chờ.
- Hệ thống thực hiện quản lý tài nguyên cho các khung giờ lịch trình của nhân viên dựa trên ngày khỏi hành.
- Nếu chọn Hủy đào tạo và có danh sách người dùng được thông báo, hệ thống gửi thông báo đẩy và gửi email thông báo cho các người dùng này.
- Nếu không tìm thấy nhân viên khác sử dụng cùng tài khoản người dùng, hệ thống xóa chữ ký trên thông tin liên hệ công việc của nhân viên.

Kết quả:
- Cập nhật các trường Lý do nghỉ việc, Ngày khỏi hành, Thông tin bổ sung.
- Sinh chứng từ ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Nhân viên: Nguyễn Văn A
- Ngày khỏi hành: 31/12/2023
- Lý do nghỉ việc: Nghỉ việc cá nhân
- Các tùy chọn chọn: Lưu trữ người dùng, Đặt ngày kết thúc.

Trạng thái và tác động:
- Hệ thống gửi email thông báo và gửi thông báo đẩy cho người dùng được thông báo.
- Hệ thống ghi Chatter.
- Hành động này không thể hoàn tác.

> **Lưu ý:** Nếu chọn Lưu trữ người dùng mà người dùng không tồn tại, hệ thống báo "User not found". Nếu người dùng đang hoạt động và thuộc nhiều công ty, hệ thống báo "The user %s is used for multiple companies and cannot be archived this way. Please proceed manually."

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Lý do nghỉ việc | Departure Reason Id | Chọn lý do nghỉ việc của nhân viên. | Chuẩn Odoo |
| Thông tin bổ sung | Additional Information | Nhập thông tin bổ sung về việc nghỉ việc. | Chuẩn Odoo |
| Ngày khỏi hành | Departure Date | Chọn ngày nhân viên chính thức khỏi hành. | Chuẩn Odoo |
| Nhân viên | Employee | Chọn nhân viên liên quan. | Chuẩn Odoo |
| Set Contract End Date | Set Contract End Date | Xác định ngày kết thúc hợp đồng hiện tại. | Chuẩn Odoo |
| Hủy đơn nghỉ phép trong tương lai | Cancel Future Time Off | Hủy bỏ các đơn nghỉ phép sau ngày này. | Chuẩn Odoo |
| Lưu trữ phân bổ của nhân viên | Archive Employee Allocations | Remove employee from existing accrual plans. | Chuẩn Odoo |
| Hủy đánh giá trong tương lai | Cancel Future Appraisals | Huyết bỏ các đánh giá sau ngày kết thúc hợp đồng. | Tùy chỉnh Xboss |
| Mẫu mail hủy kế hoạch nhận việc | Cancel Onboarding | - | Tùy chỉnh Xboss |
| Mẫu mail hủy kế hoạch nhận việc | Mail Template Cancel Onboarding | Mẫu mail hủy kế hoạch nhận việc. | Tùy chỉnh Xboss |
| Các nhân viên | Employees | Chọn danh sách nhân viên liên quan. | Tùy chỉnh Xboss |
| Lưu trữ người dùng | Archive User | L.ưu trữ người dùng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Lý do nghỉ việc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Thông tin bổ sung | Người dùng nhập | - | - | Luôn sửa được |
| Ngày khỏi hành | Người dùng nhập | mặc định _get_default_departure_date | Luôn bắt buộc | Luôn sửa được |
| Nhân viên | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Set Contract End Date | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Hủy đơn nghỉ phép trong tương lai | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Lưu trữ phân bổ của nhân viên | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Hủy đánh giá trong tương lai | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Mẫu mail hủy kế hoạch nhận việc | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu mail hủy kế hoạch nhận việc | Người dùng nhập | - | - | Luôn sửa được |
| Các nhân viên | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Lưu trữ người dùng | Người dùng nhập | mặc định True | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Lý do nghỉ việc: mặc định tính lúc tạo mới [Code]
- Ngày khỏi hành: mặc định _get_default_departure_date
- Nhân viên: mặc định tính lúc tạo mới [Code]
- Set Contract End Date: mặc định tính lúc tạo mới [Code]
- Hủy đơn nghỉ phép trong tương lai: mặc định True
- Lưu trữ phân bổ của nhân viên: mặc định True
- Hủy đánh giá trong tương lai: mặc định True
- Các nhân viên: mặc định tính lúc tạo mới [Code]
- Lưu trữ người dùng: mặc định True

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Apply | luôn hiện | - | Chuẩn bị ghi đè | có |
| Apply | ẩn khi không Các nhân viên | - | Tùy chỉnh Xboss | có |

#### Apply
- Kích hoạt: nút Apply trên Departure Wizard
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Kiểm tra người dùng: Nếu chọn Lưu trữ người dùng và người dùng không tồn tại, hệ thống báo "User not found". Nếu người dùng đang hoạt động và thuộc nhiều công ty, hệ thống báo "The user %s is used for multiple companies and cannot be archived this way. Please proceed manually."
  2. Kiểm tra hợp đồng: Nếu ngày khỏi hành trước ngày bắt đầu của hợp đồng hiện tại, hệ thống báo "Departure date can't be earlier than the start date of current contract."
  3. Thực thi các hành động chuẩn:
    - Cập nhật lý do nghỉ việc, mô tả nghỉ việc và ngày khỏi hành cho nhân viên.
    - Nếu tùy chọn kích hoạt, thực hiện lưu trữ nhân viên.
  4. Xử lý hợp đồng: Nếu chọn Đặt ngày kết thúc, hệ thống hủy các hợp đồng đang ở trạng thái Dự thảo, cập nhật ngày kết thúc cho hợp đồng hiện tại và chuyển trạng thái hợp đồng hiện tại sang Đóng nếu đang ở trạng thái Mở.
  5. Xử lý nghỉ phép và phân bổ: Nếu chọn Hủy nghỉ phép, hệ thống từ chối các đơn nghỉ phép trong tương lai của nhân viên. Nếu chọn Lưu trữ phân bổ, hệ thống lưu trữ các phân bổ của nhân viên.
  6. Xử lý đánh giá: Nếu chọn Hủy đánh giá, hệ thống hủy các đánh giá đang ở trạng thái Mới hoặc Đang chờ.
  7. Xử lý lịch trình: Hệ thống thực hiện quản lý tài nguyên cho các khung giờ lịch trình của nhân viên dựa trên ngày khỏi hành.
  8. Lưu trữ người dùng: Nếu chọn Lưu trữ người dùng và người dùng đang hoạt động, hệ thống thực hiện chuyển đổi trạng thái hoạt động của người dùng.
  9. Hủy đào tạo: Nếu chọn Hủy đào tạo và có danh sách người dùng được thông báo, hệ thống gửi thông báo đẩy và gửi email thông báo cho các người dùng này.
  10. Cập nhật liên hệ: Nếu không tìm thấy nhân viên khác sử dụng cùng tài khoản người dùng, hệ thống xóa chữ ký trên thông tin liên hệ công việc của nhân viên.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: cập nhật các trường Lý do nghỉ việc, Ngày khỏi hành, Thông tin bổ sung; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email, gửi thông báo đẩy, ghi chatter
- Hoàn tác: không hoàn tác được

#### Apply
- Kích hoạt: nút Apply trên Departure Wizard
- Ai được chạy: không Các nhân viên. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lặp qua danh sách nhân viên được chọn.
  2. Cập nhật nhân viên vào trường Nhân viên của chứng từ.
  3. Thực hiện đăng ký rời đi cho từng nhân viên:
     - Xác định người dùng liên kết với nhân viên.
     - Nếu chọn Lưu trữ người dùng:
       - Kiểm tra nếu không tìm thấy người dùng, hệ thống báo "User not found"
       - Kiểm tra nếu người dùng đang hoạt động và thuộc nhiều công ty, hệ thống báo "The user %s is used for multiple companies and cannot be archived this way. Please proceed manually."
       - Thực hiện hành vi đăng ký rời đi chuẩn của hệ thống.
       - Nếu người dùng vẫn đang hoạt động, hệ thống chuyển trạng thái người dùng thành không hoạt động.
       - Nếu chọn Hủy bỏ đào tạo và có danh sách người dùng được thông báo, hệ thống gửi thông báo "Employee did not come to work" đến các người dùng này.
     - Thực hiện hành vi đăng ký rời đi chuẩn của hệ thống.
     - Tìm kiếm các nhân viên khác sử dụng cùng người dùng liên kết. Nếu không có nhân viên nào khác, hệ thống xóa thông tin chữ ký tại mục Liên hệ công việc của nhân viên.
- Dữ liệu tự lấy: Nhân viên lấy từ danh sách nhân viên được chọn
- Kết quả: Nhân viên đổi giá trị; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi email thông báo cho người dùng được thông báo
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Apply | "User not found" | [?] |
| Bấm nút Apply | "The user %s is used for multiple companies and cannot be archived this way. Please proceed manually." | [?] |
| Bấm nút Apply | "Departure date can't be earlier than the start date of current contract." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Nhân viên | Khóa khi luôn khóa trên một số màn hình | Chưa xác định [?] |

Thêm và xóa chứng từ
*   Thêm: Chưa xác định [?]
*   Xóa: Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer: Manage all employees | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ có quyền truy cập khi thỏa mãn đồng thời các quy tắc toàn cục và ít nhất một quy tắc nhóm.

Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?]. Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng được gán.

Hệ thống hỗ trợ thực thi các chức năng vượt phân quyền cho các tác vụ cụ thể. Vai trò người dùng nhân sự có quyền xem, tạo và chỉnh sửa mẫu dữ liệu liên quan đến việc nghỉ việc. Các quyền khác của vai trò này chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-043 | Hệ thống có 4 lớp ghi đè chức năng đăng ký rời khỏi vị trí làm việc. Chỉ bản ghi đề cuối cùng và bản các tầng gọi hàm chuẩn từ bản ghi đề này mới có hiệu lực. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_departure_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là yêu cầu nghiệp vụ cụ thể của Xboss. |
| HT-NS-044 | Hệ thống chạy quyền hệ thống để tìm kiếm và quản lý các khung giờ làm việc của nhân viên khi đăng ký ngày nghỉ. | Việc sử dụng quyền hệ thống đảm bảo việc truy cập dữ liệu của các khung giờ làm việc này không bị hạn chế bởi quyền hạn của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_departure_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi hành vi chuẩn để xử lý nghiệp vụ cụ thể. |
| HT-NS-045 | Hệ thống sử dụng quyền hệ thống để truy cập danh sách người dùng nhận thông báo và kiểm tra trạng thái hoạt động của người dùng khi thực hiện quy trình nghỉ việc. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo người dùng thực hiện thao tác trên hồ sơ nhân viên có quyền truy cập dữ liệu của các công ty khác. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_departure_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để xử lý dữ liệu liên quan đến đa công ty. |
| HT-NS-046 | Hệ thống sử dụng quyền hệ thống để tìm kiếm danh sách nhân viên có cùng quyền sử dụng hệ thống của nhân viên đang thực hiện thao tác. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_departure_wizard.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_departure_wizard.md](../../_tech/nhan_su_luong/hr_departure_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
