---
title: Sửa ngày kết thúc của Lịch sử đóng góp từ lương
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.payroll.contrib.action.edit.date.end
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Sửa ngày kết thúc của Lịch sử đóng góp từ lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng cập nhật ngày kết thúc của Lịch sử đóng góp từ lương
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhân sự lương
- [Quy trình](#quy-trình): Chọn bản ghi Lịch sử đóng góp từ lương cần chỉnh sửa rồi nhấn nút Confirm
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Confirm cập nhật ngày kết thúc của Lịch sử đóng góp từ lương thành ngày kết thúc mới
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Hệ thống cập nhật ngày kết thúc mới như thế nào khi nhấn Confirm?
Cách hỏi khác: Quy trình cập nhật ngày kết thúc là gì
Hệ thống cập nhật ngày kết thúc của Lịch sử đóng góp từ lương.
Ví dụ số liệu minh họa: Nghỉ từ 05/07 đến 31/08. Phiếu lương tháng 07 (01/07 đến 31/07). Điều chỉnh ngày kết thúc về 31/07 -> Điều chỉnh thành công, tính lại ngày, giờ nghỉ.
Xem mục Nút bấm và chức năng.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Tại sao không thể điều chỉnh ngày kết thúc về 29/07 trong ví dụ?
Cách hỏi khác: Trường hợp nào không thành công khi điều chỉnh ngày kết thúc
Hệ thống không cho phép điều chỉnh thành công khi điều chỉnh ngày kết thúc về 29/07 trong trường hợp nghỉ từ 05/07 đến 31/08 và phiếu lương tháng 07 (01/07 đến 31/07).
Xem mục Nút bấm và chức năng.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Ngày kết thúc mới mặc định là gì khi tạo mới?
Cách hỏi khác: Giá trị mặc định của ngày kết thúc mới
Hệ thống mặc định lấy ngày hiện tại (fields.Date.today).
Xem mục Giá trị tự động điền.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Ai có quyền thực hiện các thao tác trên mẫu dữ liệu liên quan đến ngày kết thúc đóng góp?
Cách hỏi khác: Ai được phép chỉnh sửa ngày kết thúc đóng góp
Người dùng thuộc nhóm Nhân sự lương có quyền thực hiện các thao tác trên mẫu dữ liệu liên quan đến ngày kết thúc đóng góp.
Xem mục Phân quyền.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Hệ thống có quy tắc chặn nào khi cập nhật ngày kết thúc không?
Cách hỏi khác: Có lỗi nào hiện ra khi cập nhật ngày kết thúc không
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Nút Confirm trên Lịch sử đóng góp từ lương có tác dụng gì
Cách hỏi khác: Nút Confirm làm gì; Chức năng của nút Confirm
Nút Confirm cập nhật ngày kết thúc của Lịch sử đóng góp từ lương thành ngày kết thúc mới. Dữ liệu ngày kết thúc lấy từ trường ngày kết thúc.
Xem mục Nút bấm và chức năng.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Ngày kết thúc mới mặc định là gì khi tạo mới
Cách hỏi khác: Khi tạo mới ngày kết thúc tự điền gì; Giá trị mặc định của ngày kết thúc mới
Ngày kết thúc mới mặc định là ngày hiện tại (fields.Date.today).
Xem mục Giá trị tự động điền.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Ai có quyền chỉnh sửa ngày kết thúc đóng góp
Cách hỏi khác: Ai được quyền sửa; Phân quyền cho ngày kết thúc đóng góp
Người dùng thuộc nhóm Nhân sự lương được quyền đọc, ghi, tạo và xóa dữ liệu trên mẫu dữ liệu liên quan đến ngày kết thúc đóng góp.
Xem mục Phân quyền.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Ví dụ về việc điều chỉnh ngày kết thúc thành công
Cách hỏi khác: Cho ví dụ điều chỉnh thành công; Ví dụ thực tế
Nghỉ từ 05/07 đến 31/08. Phiếu lương tháng 07 (01/07 đến 31/07). Điều chỉnh ngày kết thúc về 31/07 -> Điều chỉnh thành công, tính lại ngày, giờ nghỉ.
Xem mục Nút bấm và chức năng.

#### Sửa ngày kết thúc của Lịch sử đóng góp từ lương: Ví dụ về việc điều chỉnh ngày kết thúc không thành công
Cách hỏi khác: Ví dụ điều chỉnh thất bại; Trường hợp không đổi được ngày kết thúc
Nghỉ từ 05/07 đến 31/08. Phiếu lương tháng 07 (01/07 đến 31/07). Điều chỉnh ngày kết thúc về 29/07 -> Không thành công.
Xem mục Nút bấm và chức năng.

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

### Các bước chính của chức năng
1. Chọn bản ghi Lịch sử đóng góp từ lương cần chỉnh sửa.
2. Nhấn nút Confirm.
3. Hệ thống thực hiện cập nhật ngày kết thúc.

> **Lưu ý:** Hệ thống không thực hiện thay đổi giá trị cho bất kỳ trường nào khi nhấn nút **Confirm** [?].

## Hướng dẫn thao tác

1. Chọn chứng từ cần chỉnh sửa.
2. Nhập thông tin vào các trường:
   - Lịch sử đóng góp từ lương
   - Ngày kết thúc mới
3. Nhấn nút Confirm.

Kết quả: Hệ thống cập nhật ngày kết thúc mới cho Lịch sử đóng góp từ lương.

## Kịch bản minh họa

Người dùng chọn bản ghi Lịch sử đóng góp từ lương có thời gian nghỉ từ 05/07 đến 31/08. Hệ thống tự điền các thông tin liên quan đến kỳ nghỉ. Người dùng nhấn nút Confirm để điều chỉnh ngày kết thúc về 31/07. Hệ thống cập nhật ngày kết thúc mới và tính lại ngày, giờ nghỉ.

### Điều chỉnh ngày kết thúc cho kỳ nghỉ dài
Người dùng chọn bản ghi Lịch sử đóng góp từ lương có thời gian nghỉ từ 23/05 đến 23/11. Hệ thống tự điền các thông tin liên quan đến kỳ nghỉ. Người dùng nhấn nút Confirm để điều chỉnh ngày kết thúc về 06/10. Hệ thống cập nhật ngày kết thúc mới và tính lại ngày, giờ nghỉ.

### Điều chỉnh ngày kết thúc không hợp lệ
Người dùng chọn bản ghi Lịch sử đóng góp từ lương có thời gian nghỉ từ 05/07 đến 31/08. Người dùng nhấn nút Confirm để điều chỉnh ngày kết thúc về 29/07. Hệ thống không thực hiện thay đổi thành công.

> **Lưu ý:** Hệ thống không thực hiện thay đổi giá trị cho bất kỳ trường nào khi nhấn nút **Confirm** [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Lịch sử đóng góp từ lương | Payroll Contribution History | Lưu trữ lịch sử đóng góp từ lương. | Tùy chỉnh Xboss |
| Ngày kết thúc mới | New End Date | Xác định ngày kết thúc mới. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Lịch sử đóng góp từ lương | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Ngày kết thúc mới | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Ngày kết thúc mới: mặc định fields.Date.today
- Lịch sử đóng góp từ lương: mặc định theo màn hình hoặc nút mở chứng từ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Confirm
- Kích hoạt: nút Confirm trên Lịch sử đóng góp từ lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Cập nhật ngày kết thúc của Lịch sử đóng góp từ lương thành ngày kết thúc mới
- Dữ liệu tự lấy: ngày kết thúc lấy từ trường ngày kết thúc
- Kết quả: ngày kết thúc của Lịch sử đóng góp từ lương đổi giá trị; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa):
  - Nghỉ từ 05/07 đến 31/08. Phiếu lương tháng 07 (01/07 đến 31/07). Điều chỉnh ngày kết thúc về 31/07 -> Điều chỉnh thành công, tính lại ngày, giờ nghỉ.
  - Nghỉ từ 23/05 đến 23/11. Phiếu lương tháng 05 (01/05 đến 31/05). Điều chỉnh ngày kết thúc về 06/10 -> Điều chỉnh thành công, tính lại ngày, giờ nghỉ.
  - Nghỉ từ 05/07 đến 31/08. Phiếu lương tháng 07 (01/07 đến 31/07). Điều chỉnh ngày kết thúc về 29/07 -> Không thành công.

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa | Khả năng thêm/xóa |
| :--- | :--- | :--- | :--- |
| Ngày kết thúc của Lịch sử đóng góp từ lương | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân sự lương được quyền đọc, ghi, tạo và xóa dữ liệu trên mẫu dữ liệu liên quan đến ngày kết thúc đóng góp [Code].

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và các nhóm quyền kế thừa. Người dùng thuộc nhóm Nhân sự lương sẽ thừa hưởng quyền từ các nhóm Quản lý nhóm lương, Người dùng nhân sự và Quản lý hợp đồng nhân viên.

Hệ thống không có trường công ty trên mẫu dữ liệu này và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống [?].

Vai trò Nhân sự lương có quyền thực hiện các thao tác trên mẫu dữ liệu liên quan đến ngày kết thúc đóng góp [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_contrib_action_edit_date_end.md](../../_tech/nhan_su_luong/hr_payroll_contrib_action_edit_date_end.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
