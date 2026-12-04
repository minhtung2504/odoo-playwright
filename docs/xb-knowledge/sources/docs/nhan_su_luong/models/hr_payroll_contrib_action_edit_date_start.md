---
title: Sửa ngày bắt đầu của Lịch sử đóng góp từ lương
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.payroll.contrib.action.edit.date.start
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Sửa ngày bắt đầu của Lịch sử đóng góp từ lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Lịch sử đóng góp từ lương
- [Ai thao tác](#phân-quyền): Nhân viên lương
- [Quy trình](#quy-trình): Chọn bản ghi Lịch sử đóng góp từ lương cần chỉnh sửa rồi nhấn nút Confirm
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Confirm kiểm tra ngày bắt đầu mới và cập nhật ngày bắt đầu của Lịch sử đóng góp từ lương
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi ngày bắt đầu mới nhỏ hơn ngày bắt đầu của Lịch sử đóng góp từ lương
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Nút Confirm trên Lịch sử đóng góp từ lương có tác dụng gì?
Cách hỏi khác: Bấm nút Confirm thì hệ thống làm gì; Chức năng của nút Confirm là gì?
Hệ thống kiểm tra ngày bắt đầu mới so với ngày bắt đầu hiện tại và cập nhật ngày bắt đầu của Lịch sử đóng góp từ lương bằng ngày bắt đầu mới. Kết quả là ngày bắt đầu của Lịch sử đóng góp từ lương thay đổi và bút toán Nợ/Có thay đổi theo trường cấu hình.
Xem mục Nút bấm và chức năng.

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Làm thế nào để cập nhật ngày bắt đầu của Lịch sử đóng góp từ lương?
Cách hỏi khác: Các bước sửa ngày bắt đầu; Cách thay đổi ngày bắt đầu?
Người dùng chọn bản ghi Lịch sử đóng góp từ lương cần chỉnh sửa, nhập giá trị vào trường Ngày bắt đầu mới và nhấn nút Confirm. Hệ thống sẽ cập nhật ngày bắt đầu mới cho bản ghi này.
Xem mục Quy trình sửa ngày bắt đầu của Lịch sử đóng góp từ lương.

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Hệ thống báo lỗi gì khi ngày bắt đầu mới nhỏ hơn ngày bắt đầu cũ?
Cách hỏi khác: Thông báo lỗi khi bấm Confirm là gì?
Hệ thống báo lỗi "The new date must be greater than or equal to the start date of the Payroll Contribution Register %s which is '%s'".
Xem mục Nút bấm và chức năng.

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Ngày bắt đầu mới mặc định là gì khi tạo mới?
Cách hỏi khác: Khi tạo mới ngày bắt đầu là bao nhiêu?
Ngày bắt đầu mới mặc định là ngày hiện tại (fields.Date.today).
Xem mục Giá trị tự động điền.

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Hệ thống kiểm tra điều kiện gì khi bấm nút Confirm?
Cách hỏi khác: Điều kiện xác nhận; Quy định khi bấm Confirm
Hệ thống kiểm tra ngày bắt đầu mới phải lớn hơn hoặc bằng ngày bắt đầu của Lịch sử đóng góp từ lương. Nếu không thỏa mãn hệ thống báo lỗi "The new date must be greater than or equal to the start date of the Payroll Contribution Register `%s` which is '%s'".
Xem mục Confirm.

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Trường Ngày bắt đầu mới tự động điền giá trị gì khi tạo mới?
Cách hỏi khác: Giá trị mặc định của Ngày bắt đầu mới; Ngày bắt đầu mới mặc định là gì
Trường Ngày bắt đầu mới mặc định lấy giá trị là ngày hiện tại (fields.Date.today).
Xem mục Giá trị tự động điền.

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Ai có quyền thực hiện các thao tác trên dữ liệu đóng góp lương?
Cách hỏi khác: Ai được quyền chỉnh sửa đóng góp lương?; Phân quyền đóng góp lương
Người dùng thuộc nhóm Nhân viên lương có quyền đọc, ghi, tạo và xóa đối với dữ liệu liên quan đến đóng góp lương.
Xem mục Phân quyền.

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Hệ thống xử lý gì sau khi nhấn nút Confirm?
Cách hỏi khác: Nút Confirm làm gì?; Quy trình xử lý Confirm
Hệ thống kiểm tra ngày bắt đầu mới so với ngày bắt đầu hiện tại và cập nhật ngày bắt đầu của Lịch sử đóng góp từ lương bằng ngày bắt đầu mới. Kết quả là ngày bắt đầu thay đổi và bút toán Nợ/Có thay đổi theo trường cấu hình.
Xem mục Confirm.

#### Sửa ngày bắt đầu của Lịch sử đóng góp từ lương: Ví dụ về việc điều chỉnh ngày kết thúc thành công là gì?
Cách hỏi khác: Ví dụ điều chỉnh ngày; Ví dụ số liệu minh họa
Đầu vào: Nghỉ từ 05/07 đến 31/08; Phiếu lương tháng 07 (01/07 - 31/07); Điều chỉnh ngày kết thúc về 31/07. Đầu ra: Điều chỉnh ngày kết thúc thành công, tính lại ngày, giờ nghỉ; Phiếu lương không bị ảnh hưởng.
Xem mục Confirm.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.

Danh mục cần khai báo trước:
- Lịch sử đóng góp từ lương

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

### Quy trình sửa ngày bắt đầu của Lịch sử đóng góp từ lương

Các bước thực hiện:
1. Chọn bản ghi Lịch sử đóng góp từ lương cần chỉnh sửa.
2. Nhấn nút Confirm.
3. Hệ thống thực hiện xử lý dựa trên logic chưa xác định [?].

Bảng chuyển trạng thái

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Confirm** | - | - |

## Hướng dẫn thao tác

1. Truy cập vào chứng từ Lịch sử đóng góp từ lương cần chỉnh sửa.
2. Nhập giá trị vào trường Ngày bắt đầu mới.
3. Nhấn nút Confirm.

Kết quả: Hệ thống cập nhật ngày bắt đầu mới cho Lịch sử đóng góp từ lương.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản điều chỉnh ngày bắt đầu của Lịch sử đóng góp từ lương

Chọn bản ghi Lịch sử đóng góp từ lương cần chỉnh sửa.

Nhấn nút Confirm.

Hệ thống kiểm tra Ngày bắt đầu mới so với Ngày bắt đầu của Lịch sử đóng góp từ lương. Nếu Ngày bắt đầu mới nhỏ hơn Ngày bắt đầu hiện tại, hệ thống báo lỗi: "The new date must be greater than or equal to the start date of the Payroll Contribution Register `%s` which is '%s'".

Hệ thống cập nhật Ngày bắt đầu của Lịch sử đóng góp từ lương bằng Ngày bắt đầu mới.

Ngày bắt đầu của Lịch sử đóng góp từ lương thay đổi. Bút toán Nợ/Có được tạo theo trường cấu hình.

Ví dụ (số liệu minh họa):
- Đầu vào: Nghỉ từ 05/07 đến 31/08; Phiếu lương tháng 07 (01/07 - 31/07); Điều chỉnh ngày kết thúc về 31/07.
- Đầu ra: Điều chỉnh ngày kết thúc thành công, tính lại ngày, giờ nghỉ; Phiếu lương không bị ảnh hưởng.

> **Lưu ý:** Hệ thống không cho phép hoàn tác sau khi nhấn nút **Confirm**.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Lịch sử đóng góp từ lương | Payroll Contribution History | Lưu trữ lịch sử đóng góp từ lương. | Tùy chỉnh Xboss |
| Ngày bắt đầu mới | New Start Date | Ngày bắt đầu của kỳ mới. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Lịch sử đóng góp từ lương | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Ngày bắt đầu mới | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Ngày bắt đầu mới: mặc định fields.Date.today
- Lịch sử đóng góp từ lương: mặc định theo màn hình hoặc nút mở chứng từ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Confirm
- Kích hoạt: nút Confirm trên Lịch sử đóng góp từ lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Ngày bắt đầu mới phải lớn hơn hoặc bằng ngày bắt đầu của Lịch sử đóng góp từ lương. Thiếu thì hệ thống báo "The new date must be greater than or equal to the start date of the Payroll Contribution Register `%s` which is '%s'"
- Các bước xử lý:
  1. Kiểm tra ngày bắt đầu mới so với ngày bắt đầu của Lịch sử đóng góp từ lương
  2. Cập nhật ngày bắt đầu của Lịch sử đóng góp từ lương bằng ngày bắt đầu mới
- Dữ liệu tự lấy: Ngày bắt đầu lấy từ trường Ngày bắt đầu
- Kết quả: Ngày bắt đầu của Lịch sử đóng góp từ lương thay đổi; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa):
  - Đầu vào: Nghỉ từ 05/07 đến 31/08; Phiếu lương tháng 07 (01/07 - 31/07); Điều chỉnh ngày kết thúc về 31/07
  - Đầu ra: Điều chỉnh ngày kết thúc thành công, tính lại ngày, giờ nghỉ; Phiếu lương không bị ảnh hưởng

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Confirm | "The new date must be greater than or equal to the start date of the Payroll Contribution Register `%s` which is '%s'" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Ngày bắt đầu của Lịch sử đóng góp từ lương | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chi tiết điều kiện:
- Cho phép thêm/xóa khi trạng thái là: Chưa xác định [?].
- Cho phép xóa chứng từ khi trạng thái là: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương có quyền đọc, ghi, tạo và xóa đối với dữ liệu liên quan đến đóng góp lương.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và các nhóm quyền kế thừa. Trong trường hợp đa công ty, hệ thống chưa xác định có trường công ty hoặc quy tắc lọc theo công ty hay không [?].

Các chức năng và menu được hiển thị dựa trên nhóm quyền của người dùng. Các nút chức năng và trường dữ liệu sẽ bị ẩn nếu người dùng không thuộc nhóm quyền quy định. Hệ thống cho phép thực hiện các tác vụ vượt phân quyền trong các trường hợp đặc biệt.

Vai trò Nhân viên lương có quyền thực hiện các thao tác trên dữ liệu đóng góp lương [Code]. Các quyền khác của vai trò này chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_contrib_action_edit_date_start.md](../../_tech/nhan_su_luong/hr_payroll_contrib_action_edit_date_start.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
