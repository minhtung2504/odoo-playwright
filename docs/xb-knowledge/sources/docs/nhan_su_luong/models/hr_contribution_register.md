---
title: Đăng ký Đóng góp từ Lương
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.payroll.contribution.register
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Đăng ký Đóng góp từ Lương

Đăng ký Đóng góp từ Lương là chứng từ dùng để quản lý việc trích đóng góp từ lương của nhân viên và công ty. Nhân viên Nhân sự và Quản lý lương sử dụng chứng từ này để đăng ký các loại đóng góp như bảo hiểm, quỹ nội bộ. Chứng từ có các trạng thái Dự thảo, Đã xác nhận, Tạm dừng, Tái tham ứng, Đã đóng và Đã huỷ.

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Đăng ký Đóng góp từ Lương dùng để quản lý việc đóng góp của nhân viên và công ty.
- [Ai thao tác](#phân-quyền): Officer
- [Quy trình](#quy-trình): Dự thảo -> Đã xác nhận -> Tạm dừng -> Tái tham gia -> Đã đóng / Đã huỷ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Suspend, Resume, Reset to draft, Close, Change Rates, Change Computation Base
- [Chặn chính](#quy-tắc-chặn): Hệ thống kiểm tra trùng lặp số đăng ký và kiểm tra số tiền đóng góp vượt quá mức tối đa hoặc thấp hơn mức tối thiểu.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Đăng ký Đóng góp từ Lương: Nhấn nút Suspend hệ thống làm gì?
Cách hỏi khác: Nút Tạm dừng có tác dụng gì?
Hệ thống chuyển trạng thái chứng từ thành Tạm dừng, sinh bản ghi lịch sử mới ở trạng thái Tạm dừng và cập nhật bút toán Nợ/Có theo trường cấu hình. Điều kiện là tình trạng hiện tại không thuộc [Đã xác nhận, Tái tham gia].
Xem mục Suspend.

#### Đăng ký Đóng góp từ Lương: Tại sao không thể nhấn nút Resume khi chứng từ đang ở trạng thái Đã đóng?
Cách hỏi khác: Tại sao không cho phép tiếp tục khi đã đóng?
Hệ thống không cho phép vì nút Resume chỉ thực hiện được khi tình trạng hiện tại không thuộc [Đã đóng, Tạm dừng].
Xem mục Resume.

#### Đăng ký Đóng góp từ Lương: Làm thế nào để khôi phục chứng từ từ trạng thái Đã huỷ?
Cách hỏi khác: Cách đưa chứng từ về dự thảo?
Người dùng nhấn nút Reset to draft khi chứng từ đang ở trạng thái Đã huỷ. Hệ thống sẽ cập nhật trạng thái của Đăng ký Đóng góp từ Lương về Dự thảo.
Xem mục Reset to draft.

#### Đăng ký Đóng góp từ Lương: Nhấn nút Close hệ thống xử lý như thế nào?
Cách hỏi khác: Nút Đóng hoạt động ra sao?
Hệ thống cập nhật Ngày đến của lịch sử hiện tại thành ngày đóng trừ đi 1 ngày, tạo bản ghi lịch sử mới với trạng thái Đã đóng và chuyển trạng thái của Đăng ký Đóng góp từ Lương thành Đã đóng. Điều kiện là tình trạng hiện tại phải thuộc [Đã xác nhận, Tạm dừng, Tái tham gia].
Xem mục Close.

#### Đăng ký Đóng góp từ Lương: Tại sao không thể sửa trường Ngày Tạm dừng?
Cách hỏi khác: Tại sao không cho sửa ngày tạm dừng?
Hệ thống không cho phép sửa trường này vì nó thuộc nhóm trường không cho phép chỉnh sửa thủ công ở tất cả các trạng thái.
Xem mục Sửa và xóa theo trạng thái.

#### Đăng ký Đóng góp từ Lương: Làm thế nào để thay đổi tỷ lệ đóng góp?
Cách hỏi khác: Cách cập nhật tỷ lệ?
Người dùng nhấn nút Change Rates và cập nhật thông tin cần thiết. Điều kiện là tình trạng hiện tại không thuộc [Đã xác nhận, Tái tham gia].
Xem mục Thay đổi tỷ lệ.

#### Đăng ký Đóng góp từ Lương: Làm thế nào để đóng chứng từ này?
Cách hỏi khác: Cách đóng đăng ký đóng góp; Quy trình đóng chứng từ.
Người dùng nhấn nút Close khi chứng từ đang ở trạng thái Đã xác nhận, Tạm dừng hoặc Tái tham gia. Hệ thống sẽ kiểm tra ngày đóng và cập nhật Ngày đến của lịch sử hiện tại thành ngày đóng trừ đi 1 ngày trước khi chuyển trạng thái sang Đã đóng.
Ví dụ (số liệu minh họa): Đăng ký có trạng thái Tạm dừng, Ngày từ là 01/01/2023, Ngày tạm dừng là 05/01/2023. Người dùng nhấn Close với Ngày đến là 10/01/2023 -> Hệ thống cập nhật Ngày đến của lịch sử hiện tại thành 09/01/2023, tạo lịch sử mới và chuyển trạng thái Đăng ký thành Đã đóng.
Xem mục Nút bấm và chức năng (Close).

#### Đăng ký Đóng góp từ Lương: Ai có quyền thực hiện các thao tác trên chứng từ này?
Cách hỏi khác: Ai được phép thực hiện?
Người dùng có vai trò Officer được phép thực hiện các thao tác như Confirm, Reset to draft, Resume, Change Computation Base, Change Rates, Suspend, Close, Cancel.
Xem mục Quy trình.

#### Đăng ký Đóng góp từ Lương: Làm thế nào để tiếp tục sau khi đã tạm dừng?
Cách hỏi khác: Cách Resume; Cách tiếp tục đóng góp.
Người dùng nhấn nút Resume khi chứng từ không ở trạng thái Đã đóng hoặc Tạm dừng. Hệ thống sẽ kiểm tra ngày tái tham gia và cập nhật các trường cấu hình từ ngữ cảnh nếu có.
Xem mục Nút bấm và chức năng (Resume).

#### Đăng ký Đóng góp từ Lương: Làm thế nào để hủy một chứng từ?
Cách hỏi khác: Cách hủy đăng ký đóng góp; Hủy chứng từ.
Người dùng nhấn nút Cancel khi chứng từ không ở trạng thái Đã đóng, Đã xác nhận hoặc Tái tham gia.
Xem mục Quy trình.

#### Đăng ký Đóng góp từ Lương: Làm thế nào để khôi phục lại bản dự thảo từ một chứng từ đã hủy?
Cách hỏi khác: Cách Reset to draft; Khôi phục bản dự thảo.
Người dùng chọn chứng từ đang ở trạng thái Đã huỷ và nhấn nút Reset to draft. Hệ thống sẽ cập nhật trạng thái của Đăng ký Đóng góp từ Lương về Dự thảo.
Xem mục Khôi phục dự thảo.

#### Đăng ký Đóng góp từ Lương: Làm thế nào để tạm dừng đóng góp?
Cách hỏi khác: Cách Suspend; Tạm dừng đóng góp.
Người dùng nhấn nút Suspend khi chứng từ không thuộc trạng thái Đã xác nhận hoặc Tái tham gia. Hệ thống sẽ kiểm tra ngày Tạm dừng và cập nhật trạng thái thành Tạm dừng.
Xem mục Nút bấm và chức năng (Suspend).

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Payroll ‣ Contracts ‣ Payroll Contribution Register.

Các danh mục cần khai báo trước:
- Nhân viên
- Tiền tệ
- Công ty
- Kiểu
- Ghi nhận Đóng góp của Nhân viên
- Đối tác nhận đóng góp

Cách cấp số chứng từ: không có.

## Quy trình

Dự thảo -> Đã xác nhận -> Tạm dừng -> Tái tham gia -> Đã đóng / Đã huỷ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Đã xác nhận | Confirm | Officer | Tình trạng khác Dự thảo [Code] |
| Dự thảo | Dự thảo | Reset to draft | Officer | Tình trạng khác Đã huỷ |
| Tạm dừng | Tái tham gia | Resume | Officer | Tình trạng không thuộc [Đã đóng, Tạm dừng] |
| Dự thảo | Dự thảo | Change Computation Base | Officer | Tình trạng không thuộc [Đã xác nhận, Tái tham gia] |
| Dự thảo | Dự thảo | Change Rates | Officer | Tình trạng không thuộc [Đã xác nhận, Tái tham gia] |
| Dự thảo | Tạm dừng | Suspend | Officer | Tình trạng không thuộc [Đã xác nhận, Tái tham gia] |
| Dự thảo | Đã đóng | Close | Officer | Tình trạng không thuộc [Đã xác nhận, Tạm dừng, Tái tham gia] |
| Dự thảo | Đã huỷ | Cancel | Officer | Tình trạng không thuộc [Đã đóng, Đã xác nhận, Tái tham gia] |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Payroll Contribution Register.
2. Chọn tạo mới chứng từ Đăng ký Đóng góp từ Lương.
3. Nhập các thông tin bắt buộc:
    - Nhân viên
    - Kiểu
    - Khối tính toán
    - Số ngày trong tháng
    - Phương pháp tính toán
    - Từ ngày
4. Hệ thống mặc định trạng thái là Dự thảo.
5. Nhấn Confirm để xác nhận chứng từ.
Kết quả: Chứng từ chuyển sang trạng thái Đã xác nhận.

### Thay đổi cơ sở tính toán
1. Chọn chứng từ đang ở trạng thái không phải Đã xác nhận hoặc Tái tham gia.
2. Nhấn Change Computation Base.
3. Cập nhật thông tin cần thiết.
Kết quả: Hệ thống cập nhật cơ sở tính toán cho chứng từ.

### Thay đổi tỷ lệ
1. Chọn chứng từ đang ở trạng thái không phải Đã xác nhận hoặc Tái tham gia.
2. Nhấn Change Rates.
3. Cập nhật thông tin cần thiết.
Kết quả: Hệ thống cập nhật tỷ lệ cho chứng từ.

### Tạm dừng
1. Chọn chứng từ đang ở trạng thái không phải Đã xác nhận hoặc Tái tham gia.
2. Nhấn Suspend.
Kết quả: Chứng từ chuyển sang trạng thái Tạm dừng.

### Tiếp tục
1. Chọn chứng từ đang ở trạng thái không phải Đã đóng hoặc Tạm dừng.
2. Nhấn Resume.
Kết quả: Chứng từ chuyển sang trạng thái hoạt động trở lại.

### Đóng
1. Chọn chứng từ đang ở trạng thái không phải Đã xác nhận, Tạm dừng hoặc Tái tham gia.
2. Nhấn Close.
Kết quả: Chứng từ chuyển sang trạng thái Đã đóng.

### Hủy
1. Chọn chứng từ đang ở trạng thái không phải Đã đóng, Đã xác nhận hoặc Tái tham gia.
2. Nhấn Cancel.
Kết quả: Chứng từ chuyển sang trạng thái Đã huỷ.

### Khôi phục dự thảo
1. Chọn chứng từ đang ở trạng thái Đã huỷ.
2. Nhấn Reset to draft.
Kết quả: Chứng từ trở về trạng thái Dự thảo.

### Xem phiếu lương
1. Nhấn Xem phiếu lương để xem thông tin liên quan.
Kết quả: Hệ thống hiển thị phiếu lương.

## Kịch bản minh họa

Kịch bản này mô tả quy trình khi một khoản đóng góp từ lương cần được tạm dừng tại một thời điểm cụ thể.

1. Người dùng chọn Đăng ký Đóng góp từ Lương đang ở trạng thái Dự thảo.
2. Người dùng nhấn nút Tạm dừng.
3. Hệ thống kiểm tra điều kiện:
   - Ngày Tạm dừng không được nhỏ hơn ngày Từ.
   - Ngày Tạm dừng không được trước ngày bắt đầu của dòng lịch sử hiện tại.
4. Hệ thống thực hiện các bước sau:
   - Cập nhật ngày Đến của dòng lịch sử hiện tại thành ngày Tạm dừng trừ đi 1 ngày.
   - Tạo bản ghi lịch sử mới với ngày Bắt đầu là ngày Tạm dừng và trạng thái Tạm dừng.
   - Cập nhật trạng thái của Đăng ký Đóng góp từ Lương thành Tạm dừng.
5. Kết quả:
   - Trạng thái Đăng ký Đóng góp từ Lương chuyển sang Tạm dừng.
   - Hệ thống sinh bản ghi lịch sử mới ở trạng thái Tạm dừng.
   - Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Ngày Từ: 01/01/2023
- Ngày Tạm dừng: 15/01/2023
- Ngày Đến của dòng lịch sử hiện tại sau khi cập nhật: 14/01/2023

### Kịch bản Tái tham gia đóng góp
Kịch bản này mô tả quy trình tiếp tục đóng góp sau khi đã thực hiện Tạm dừng.

1. Người dùng chọn Đăng ký Đóng góp từ Lương đang ở trạng thái Tạm dừng.
2. Người dùng nhấn nút Tái tham gia.
3. Hệ thống kiểm tra điều kiện:
   - Ngày tái tham gia không được trước ngày tạm dừng.
   - Ngày tái tham gia là bắt buộc.
   - Ngày tái tham gia không được trước ngày bắt đầu của lịch sử hiện tại.
4. Hệ thống thực hiện các bước sau:
   - Cập nhật ngày đến của lịch sử hiện tại thành ngày trước ngày tái tham gia 1 ngày.
   - Tạo bản ghi lịch sử mới với ngày bắt đầu là ngày tái tham gia và trạng thái là Tái tham gia.
   - Cập nhật trạng thái của Đăng ký Đóng góp từ Lương thành Tái tham gia.
   - Cập nhật các trường cấu hình từ ngữ cảnh nếu có: Cơ sở đóng góp, Tỷ lệ đóng góp của nhân viên, Tỷ lệ đóng góp của công ty.
5. Kết quả:
   - Trạng thái Đăng ký Đóng góp từ Lương chuyển sang Tái tham gia.
   - Hệ thống sinh bản ghi lịch sử ở trạng thái Tái tham gia.
   - Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.
   - Hệ thống ghi nhật ký vào chatter.

Số liệu minh họa:
- Ngày Tạm dừng: 15/01/2023
- Ngày tái tham gia: 20/01/2023
- Ngày Đến của lịch sử hiện tại sau khi cập nhật: 19/01/2023

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (24 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhân viên | Employee | Chọn nhân viên đăng ký đóng góp. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty. | Tùy chỉnh Xboss |
| Kiểu | Type | Chọn kiểu đóng góp từ lương. | Tùy chỉnh Xboss |
| Khối tính toán | Computation Block | Chọn khối tính toán tối thiểu. | Tùy chỉnh Xboss |
| Số ngày trong tháng | Days in Month | Chọn số ngày trong tháng để tính toán. | Tùy chỉnh Xboss |
| Phương pháp tính toán | Computation Method | Chọn phương pháp tính toán. | Tùy chỉnh Xboss |
| Số ngày không hưởng lương tối đa | Maximum Unpaid Days | Nhập số ngày không hưởng lương tối đa. | Tùy chỉnh Xboss |
| Số đăng ký | Registration Number | Nhập số đăng ký chính thức. | Tùy chỉnh Xboss |
| Từ ngày | Date From | Chọn ngày bắt đầu đăng ký đóng góp. | Tùy chỉnh Xboss |
| Ngày Tạm dừng | Date Suspended | Chọn ngày tạm dừng đóng góp. | Tùy chỉnh Xboss |
| Ngày Tái tham gia | Date Resumed | Chọn ngày tái tham gia đóng góp. | Tùy chỉnh Xboss |
| Đến ngày | Date To | Chọn ngày dừng đóng góp. | Tùy chỉnh Xboss |
| Cơ sở tính toán | Computation Base | Nhập cơ sở tính toán đóng góp. | Tùy chỉnh Xboss |
| Ghi nhận Đóng góp của Nhân viên | Employee Contribution Register | Liên kết với ghi nhận đóng góp của nhân viên. | Tùy chỉnh Xboss |
| Tỷ lệ đóng góp của Nhân viên | Employee Contribution Rate | Nhập tỷ lệ đóng góp của nhân viên. | Tùy chỉnh Xboss |
| Tỷ lệ đóng góp của Công ty (%) | Company Contribution Rate (%) | Nhập tỷ lệ đóng góp của công ty. | Tùy chỉnh Xboss |
| Chi tiết tính toán dòng phiếu lương | Payslip Line Computation Details | - | Tùy chỉnh Xboss |
| Đối tác nhận đóng góp | Contribution Partner | - | Tùy chỉnh Xboss |
| Tình trạng | Status | Chọn tình trạng đăng ký đóng góp. | Tùy chỉnh Xboss |
| Lịch sử đóng góp từ lương | Payroll Contribution History | - | Tùy chỉnh Xboss |
| Dòng lịch sử hiện tại | Current History Line | - | Tùy chỉnh Xboss |
| Đóng góp tối đa hàng tháng bởi Nhân viên | Monthly Max. Contribution by Employee | Nhập mức đóng góp tối đa hàng tháng của nhân viên. | Tùy chỉnh Xboss |
| Đóng góp tối đa hàng tháng bởi Công ty | Monthly Max. Contribution by Company | Nhập mức đóng góp tối đa hàng tháng của công ty. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhân viên | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Tiền tệ | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Kiểu | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Khối tính toán | Tự tính | mặc định Tháng; tự tính từ Kiểu (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Số ngày trong tháng | Tự tính | mặc định Cố định 28 ngày; tự tính từ Kiểu (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Phương pháp tính toán | Tự tính | tự tính từ Kiểu (có lưu) | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Số ngày không hưởng lương tối đa | Tự tính | tự tính từ Kiểu (có lưu) | - | Khóa khi Tình trạng khác Dự thảo |
| Số đăng ký | Người dùng nhập | - | - | Luôn sửa được |
| Từ ngày | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Tình trạng khác Dự thảo |
| Ngày Tạm dừng | Hệ thống điền | - | - | Không sửa tay |
| Ngày Tái tham gia | Hệ thống điền | - | - | Không sửa tay |
| Đến ngày | Hệ thống điền | - | - | Không sửa tay |
| Cơ sở tính toán | Người dùng nhập | - | - | Khóa khi Tình trạng khác Dự thảo |
| Ghi nhận Đóng góp của Nhân viên | Tự lấy | lấy từ Kiểu | - | Luôn sửa được |
| Tỷ lệ đóng góp của Nhân viên | Tự tính | tự tính từ Kiểu (có lưu) | - | Khóa khi Tình trạng khác Dự thảo |
| Tỷ lệ đóng góp của Công ty (%) | Tự tính | tự tính từ Kiểu (có lưu) | - | Khóa khi Tình trạng khác Dự thảo |
| Chi tiết tính toán dòng phiếu lương | Tự tính | tự tính | - | Luôn sửa được |
| Đối tác nhận đóng góp | Tự lấy | lấy từ Kiểu | - | Luôn sửa được |
| Tình trạng | Hệ thống điền | mặc định Dự thảo | Luôn bắt buộc | Không sửa tay |
| Lịch sử đóng góp từ lương | Hệ thống điền | - | - | Không sửa tay |
| Dòng lịch sử hiện tại | Tự tính | tự tính từ Lịch sử đóng góp từ lương (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đóng góp tối đa hàng tháng bởi Nhân viên | Tự lấy | lấy từ Kiểu | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đóng góp tối đa hàng tháng bởi Công ty | Tự lấy | lấy từ Kiểu | - | Không sửa tay (tự tính hoặc tự lấy) |

### Trường lựa chọn

Giá trị của Khối tính toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày | Tính toán dựa trên đơn vị ngày |
| Tuần | Tính toán dựa trên đơn vị tuần |
| Tháng | Tính toán dựa trên đơn vị tháng |

Giá trị của Số ngày trong tháng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cố định 28 ngày | - |
| Linh hoạt | - |

Giá trị của Phương pháp tính toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Làm tròn thời gian làm việc | - |
| Giới hạn số ngày không hưởng lương | - |

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | - |
| Đã xác nhận | - |
| Tạm dừng | - |
| Tái tham gia | - |
| Đã đóng | - |
| Đã huỷ | - |

## Giá trị tự động điền

Lúc tạo mới:
- Khối tính toán: mặc định Tháng; tự tính từ Kiểu (có lưu)
- Số ngày trong tháng: mặc định Cố định 28 ngày; tự tính từ Kiểu (có lưu)
- Từ ngày: mặc định tính lúc tạo mới [Code]
- Tình trạng: mặc định Dự thảo
- Nhân viên: mặc định theo màn hình hoặc nút mở chứng từ
- Kiểu: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Khối tính toán, Số ngày trong tháng, Phương pháp tính toán, Số ngày không hưởng lương tối đa, Tỷ lệ đóng góp của Nhân viên, Tỷ lệ đóng góp của Công ty (%), Dòng lịch sử hiện tại

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Reset to draft | ẩn khi Tình trạng khác Đã huỷ | Officer | Tùy chỉnh Xboss | có |
| Confirm | ẩn khi Tình trạng khác Dự thảo | Officer | Tùy chỉnh Xboss | chưa lập |
| Change Computation Base | ẩn khi Tình trạng không thuộc [Đã xác nhận, Tái tham gia] | Officer | Tùy chỉnh Xboss | có |
| Change Rates | ẩn khi Tình trạng không thuộc [Đã xác nhận, Tái tham gia] | Officer | Tùy chỉnh Xboss | có |
| Suspend | ẩn khi Tình trạng không thuộc [Đã xác nhận, Tái tham gia] | Officer | Tùy chỉnh Xboss | có |
| Resume | ẩn khi Tình trạng không thuộc [Đã đóng, Tạm dừng] | Officer | Tùy chỉnh Xboss | có |
| Close | ẩn khi Tình trạng không thuộc [Đã xác nhận, Tạm dừng, Tái tham gia] | Officer | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Tình trạng không thuộc [Đã đóng, Đã xác nhận, Đã xác nhận, Tái tham gia] | Officer | Tùy chỉnh Xboss | có |
| action_view_payslips | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Suspend
- Kích hoạt: nút Suspend trên Đăng ký Đóng góp từ Lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Đã xác nhận, Tái tham gia]. Thiếu thì hệ thống báo "You cannot suspend the contribution register '%s' while its state is neither Confirmed nor Resumed nor Done."
- Các bước xử lý:
  1. Kiểm tra ngày Tạm dừng có nhỏ hơn ngày Từ hay không. Nếu nhỏ hơn hệ thống báo "The Date Suspended (%s) must NOT be earlier than the Date From (%s)"
  2. Kiểm tra ngày Tạm dừng có trùng hoặc trước ngày bắt đầu của dòng lịch sử hiện tại hay không. Nếu trước hệ thống báo "The date `%s` is not valid for the `%s` for %s. You may have two options as below: * Specifying a date that is later than or equal to `%s`; * Excluding the above mentioned register from modification if you want to continue with the others;"
  3. Cập nhật ngày Đến của dòng lịch sử hiện tại thành ngày Tạm dừng trừ đi 1 ngày
  4. Tạo bản ghi lịch sử mới với ngày Bắt đầu là ngày Tạm dừng và trạng thái Tạm dừng
  5. Cập nhật dòng lịch sử hiện tại và trạng thái của Đăng ký Đóng góp từ Lương thành Tạm dừng
- Dữ liệu tự lấy: -
- Kết quả: trường trạng thái đổi thành Tạm dừng; sinh bản ghi lịch sử mới ở trạng thái Tạm dừng; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Resume
- Kích hoạt: nút Resume trên Đăng ký Đóng góp từ Lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Đã đóng, Tạm dừng]. Thiếu thì hệ thống báo "You cannot resume the contribution register '%s' while its state is neither Suspended nor Done."
- Các bước xử lý:
  1. Hệ thống kiểm tra ngày tái tham gia không được trước ngày tạm dừng. Nếu vi phạm báo "The Date Resumed (%s) must NOT be earlier than the Date Suspended (%s)"
  2. Hệ thống kiểm tra ngày tái tham gia có bắt buộc. Nếu thiếu báo "Date Resumed is required!"
  3. Hệ thống kiểm tra ngày tái tham gia không được trước ngày bắt đầu của lịch sử hiện tại. Nếu vi phạm báo "The date `%s` is not valid for the `%s` for %s. You may have two options as below: * Specifying a date that is later than or equal to `%s`; * Excluding the above mentioned register from modification if you want to continue with the others;"
  4. Hệ thống cập nhật ngày đến của lịch sử hiện tại thành ngày trước ngày tái tham gia 1 ngày.
  5. Hệ thống tạo bản ghi lịch sử mới với ngày bắt đầu là ngày tái tham gia và trạng thái là Tái tham gia.
  6. Hệ thống cập nhật trạng thái của Đăng ký Đóng góp từ Lương thành Tái tham gia.
  7. Hệ thống cập nhật các trường cấu hình từ ngữ cảnh nếu có: Cơ sở đóng góp, Tỷ lệ đóng góp của nhân viên, Tỷ lệ đóng góp của công ty.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành Tái tham gia; sinh bản ghi lịch sử ở trạng thái Tái tham gia; bút toán Nợ/Có theo ghi theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Reset to draft
- Kích hoạt: nút Reset to draft trên Đăng ký Đóng góp từ Lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng khác Đã huỷ. Thiếu thì hệ thống báo "You cannot set an payroll contribution register back to draft state while its state is not Cancelled!"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái hiện tại của Đăng ký Đóng góp từ Lương
  2. Hệ thống cập nhật trạng thái của Đăng ký Đóng góp từ Lương về Dự thảo
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái Đăng ký Đóng góp từ Lương đổi thành Dự thảo; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Close
- Kích hoạt: nút Close trên Đăng ký Đóng góp từ Lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng phải thuộc [Đã xác nhận, Tạm dừng, Tái tham gia]. Thiếu thì hệ thống báo "You cannot mark the contribution register '%s' as Closed while its state is neither Suspended nor Confirmed nor Resumed."
- Các bước xử lý:
  1. Hệ thống kiểm tra ngày đóng (lấy từ ngữ cảnh hoặc trường Ngày đến hoặc ngày hiện tại) có nhỏ hơn Ngày từ, Ngày tạm dừng hoặc Ngày tái tham gia hay không. Nếu nhỏ hơn, hệ thống báo lỗi tương ứng.
  2. Hệ thống kiểm tra ngày đóng có nhỏ hơn Ngày bắt đầu của lịch sử hiện tại hay không. Nếu nhỏ hơn, hệ thống báo lỗi "The date `%s` is not valid for the `%s` for %s...".
  3. Hệ thống cập nhật Ngày đến của lịch sử hiện tại thành ngày đóng trừ đi 1 ngày.
  4. Hệ thống tạo bản ghi lịch sử mới với trạng thái Đã đóng và Ngày đến là ngày đóng.
  5. Hệ thống cập nhật Ngày đến, ID lịch sử hiện tại và chuyển trạng thái sang Đã đóng.
- Dữ liệu tự lấy: Ngày đến lấy từ ngữ cảnh hoặc trường Ngày đến hoặc ngày hiện tại
- Kết quả: trạng thái đổi thành Đã đóng; sinh bản ghi lịch sử ở trạng thái Đã đóng; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Đăng ký có trạng thái Tạm dừng, Ngày từ là 01/01/2023, Ngày tạm dừng là 05/01/2023. Người dùng nhấn Close với Ngày đến là 10/01/2023 -> Hệ thống cập nhật Ngày đến của lịch sử hiện tại thành 09/01/2023, tạo lịch sử mới và chuyển trạng thái Đăng ký thành Đã đóng.

#### Change Rates
- Kích hoạt: nút Change Rates trên Đăng ký Đóng góp từ Lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Đã xác nhận, Tái tham gia]. Thiếu thì hệ thống báo "Please specify the date on which the Payroll Contribution Rate change happened!"
- Các bước xử lý:
  1. Hệ thống kiểm tra ngày thay đổi. Nếu không có ngày, hệ thống báo lỗi "Please specify the date on which the Payroll Contribution Rate change happened!"
  2. Hệ thống kiểm tra ngày nhập vào có hợp lệ không. Nếu ngày nhập vào nhỏ hơn ngày bắt đầu của dòng lịch sử hiện tại, hệ thống báo lỗi "The date `%s` is not valid for the `%s` for %s. You may have two options as below: * Specifying a date that is later than or equal to `%s`; * Excluding the above mentioned register from modification if you want to continue with the others;"
  3. Hệ thống xác định dữ liệu cần cập nhật dựa trên tỷ lệ đóng góp của nhân viên và tỷ lệ đóng góp của công ty từ thông tin nhập vào.
  4. Nếu ngày nhập vào trùng với ngày bắt đầu của dòng lịch sử hiện tại, hệ thống cập nhật trực tiếp vào dòng lịch sử đó.
  5. Nếu ngày nhập vào khác với ngày bắt đầu của dòng lịch sử hiện tại, hệ thống cập nhật ngày kết thúc cho dòng lịch sử hiện tại (là ngày trước ngày nhập vào 1 ngày) và tạo dòng lịch sử mới với ngày bắt đầu là ngày vừa nhập.
  6. Hệ thống cập nhật các trường tỷ lệ đóng góp tương ứng trên bản ghi.
- Dữ liệu tự lấy: -
- Kết quả: Cập nhật các trường tỷ lệ đóng góp; sinh bản ghi lịch sử mới (nếu cần); bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Change Computation Base
- Kích hoạt: nút Change Computation Base trên Đăng ký Đóng góp từ Lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Đã xác nhận, Tái tham gia]. Thiếu thì hệ thống báo "Please specify the date on which the Computation Base is changed"
- Các bước xử lý:
  1. Hệ thống kiểm tra ngày chọn có hợp lệ không. Nếu ngày chọn nhỏ hơn ngày bắt đầu của dòng lịch sử hiện tại, hệ thống báo lỗi: "The date `...` is not valid for the `...` for ... You may have two options as below: * Specifying a date that is later than or equal to `...`; * Excluding the above mentioned register from modification if you want to continue with the others;"
  2. Hệ thống kiểm tra ngày chọn có nhỏ hơn trường Từ ngày của Đăng ký Đóng góp từ Lương không. Nếu nhỏ hơn, hệ thống báo lỗi [?].
  3. Nếu ngày chọn bằng với ngày bắt đầu của dòng lịch sử hiện tại:
     - Hệ thống cập nhật trường Cơ sở tính toán của dòng lịch sử hiện tại theo giá trị mới nhập.
  4. Nếu ngày chọn lớn hơn ngày bắt đầu của dòng lịch sử hiện tại:
     - Hệ thống cập nhật trường Ngày kết thúc của dòng lịch sử hiện tại thành ngày trước 1 ngày so với ngày vừa nhập.
     - Hệ thống tạo dòng lịch sử mới với ngày bắt đầu là ngày vừa nhập, trạng thái Đã xác nhận.
     - Hệ thống cập nhật trường Cơ sở tính toán và trường Dòng lịch sử hiện tại của Đăng ký Đóng góp từ Lương.
- Dữ liệu tự lấy: -
- Kết quả: trường Cơ sở tính toán đổi giá trị; sinh dòng lịch sử mới ở trạng thái Đã xác nhận; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Ngày chọn là 2023-01-01, ngày bắt đầu của lần thay đổi trạng thái cuối cùng là 2023-01-01 -> Hệ thống cập nhật Cơ sở tính toán cho dòng lịch sử hiện tại.

- Kích hoạt: nút Cancel trên Đăng ký Đóng góp từ Lương
- Ai được chạy: Officer. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tình trạng không thuộc [Đã đóng, Đã xác nhận, Tái tham gia]. Thiếu thì hệ thống báo "You may not be able to cancel the Payroll Contribution Register '%s' while its state is neither Confirmed nor Suspended nor Resumed nor Done."
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu Đăng ký Đóng góp từ Lương có liên kết với dòng phiếu lương (Số lượng phiếu lương > 0), nếu có hệ thống báo "You cannot set cancel a payroll contribution register while it links to a payslip line"
  2. Hệ thống cập nhật trạng thái thành Đã huỷ
  3. Hệ thống xóa bỏ các giá trị ngày Tạm dừng, ngày Tái tham gia và ngày đến
- Dữ liệu tự lấy: -
- Kết quả: Tình trạng đổi thành Đã huỷ; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem phiếu lương trên Đăng ký Đóng góp từ Lương
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách phiếu lương từ các dòng đóng góp từ lương của bản ghi hiện tại.
  2. Hệ thống xác định hành động hiển thị cửa sổ phiếu lương.
  3. Nếu danh sách phiếu lương có nhiều hơn 1 phiếu, hệ thống lọc danh sách phiếu lương theo danh sách ID thu thập được.
  4. Nếu danh sách phiếu lương chỉ có 1 phiếu, hệ thống hiển thị trực tiếp biểu mẫu của phiếu lương đó.
- Dữ liệu tự lấy: danh sách phiếu lương lấy từ các dòng đóng góp từ lương
- Kết quả: hiển thị cửa sổ phiếu lương; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Confirm.

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Nhân viên, Kiểu, Số đăng ký | "There is another registration with the same employee and same registration number of %s. Please use that existing one instead of creating new one, or enter another registration number." | [?] |
| Lưu thay đổi Nhân viên, Kiểu, Từ ngày | "The employee '%s' currently has a registration with the same payroll contribution type that overlapping the duration of this registration. Please re-input Date From of this registration" | [?] |
| Lưu thay đổi Nhân viên, Kiểu, Từ ngày | "The employee '%s' currently has a registration with the same payroll contribution type that overlapping the duration of this registration. Please re-input Date To of this registration" | [?] |
| Lưu thay đổi Nhân viên, Kiểu, Từ ngày | "The employee '%s' currently has a registration with the same payroll contribution type that overlapping the duration of this registration. Please close/delete that registration before creating a new one." | [?] |
| Lưu | "You may not be able to delete the payroll contribution register '%s' while its state is not Draft." | [?] |
| Lưu thay đổi Cơ sở tính toán, Đóng góp tối đa hàng tháng bởi Nhân viên, Đóng góp tối đa hàng tháng bởi Công ty | "Amount %s is greater than the Max. Contribution Base which is %s Please enter an amount less than or equal to this." | [?] |
| Lưu thay đổi Cơ sở tính toán, Đóng góp tối đa hàng tháng bởi Nhân viên, Đóng góp tối đa hàng tháng bởi Công ty | "Amount %s is less than the Min. Contribution Base which is %s Please enter an amount greater than or equal to this." | [?] |
| Lưu thay đổi Cơ sở tính toán, Đóng góp tối đa hàng tháng bởi Nhân viên, Đóng góp tối đa hàng tháng bởi Công ty | "Amount %s is greater than the Max. Contribution by Employee which is %s Please enter an amount less than or equal to this." | [?] |
| Lưu thay đổi Cơ sở tính toán, Đóng góp tối đa hàng tháng bởi Nhân viên, Đóng góp tối đa hàng tháng bởi Công ty | "Amount %s is greater than the Max. Contribution by Company which is %s Please enter an amount less than or equal to this." | [?] |
| Bấm nút Reset to draft | "You cannot set an payroll contribution register back to draft state while its state is not Cancelled!" | [?] |
| Bấm nút Change Computation Base | "Please specify the date on which the Computation Base is changed" | [?] |
| Bấm nút Change Rates | "Please specify the date on which the Payroll Contribution Rate change happened!" | [?] |
| Bấm nút Suspend | "You cannot suspend the contribution register '%s' while its state is neither Confirmed nor Resumed nor Done." | [?] |
| Bấm nút Suspend | "The Date Suspended (%s) must NOT be earlier than the Date From (%s)" | [?] |
| Bấm nút Resume | "You cannot resume the contribution register '%s' while its state is neither Suspended nor Done." | [?] |
| Bấm nút Resume | "The Date Resumed (%s) must NOT be earlier than the Date Suspended (%s)" | [?] |
| Bấm nút Resume | "Date Resumed is required!" | [?] |
| Bấm nút Close | "You cannot mark the contribution register '%s' as Closed while its state is neither Suspended nor Confirmed nor Resumed." | [?] |
| Bấm nút Close | "The Closed Date (%s) must NOT be earlier than the Date From (%s)" | [?] |
| Bấm nút Close | "The Closed Date (%s) must NOT be earlier than the Date Suspended (%s)" | [?] |
| Bấm nút Close | "The Closed Date (%s) must NOT be earlier than the Date Resumed (%s)" | [?] |
| Bấm nút Cancel | "You may not be able to cancel the Payroll Contribution Register '%s' while its state is neither Confirmed nor Suspended nor Resumed nor Done." | [?] |
| Bấm nút Cancel | "You cannot set cancel a payroll contribution register while it links to a payslip line" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Nhân viên | Dự thảo | Cho phép sửa |
| Kiểu | Dự thảo | Cho phép sửa |
| Khối tính toán | Dự thảo | Cho phép sửa |
| Số ngày trong tháng | Dự thảo | Cho phép sửa |
| Phương pháp tính toán | Dự thảo | Cho phép sửa |
| Số ngày không hưởng lương tối đa | Dự thảo | Cho phép sửa |
| Từ ngày | Dự thảo | Cho phép sửa |
| Cơ sở tính toán | Dự thảo | Cho phép sửa |
| Tỷ lệ đóng góp của Nhân viên | Dự thảo | Cho phép sửa |
| Tỷ lệ đóng góp của Công ty (%) | Dự thảo | Cho phép sửa |
| Ngày Tạm dừng | Tất cả trạng thái | Không cho phép sửa |
| Ngày Tái tham gia | Tất cả trạng thái | Không cho phép sửa |
| Đến ngày | Tất cả trạng thái | Không cho phép sửa |
| Tình trạng | Tất cả trạng thái | Không cho phép sửa |
| Lịch sử đóng góp từ lương | Tất cả trạng thái | Không cho phép sửa |
| Dòng lịch sử hiện tại | Tất cả trạng thái | Không cho phép sửa |
| Đóng góp tối đa hàng tháng bởi Nhân viên | Tất cả trạng thái | Không cho phép sửa |
| Đóng góp tối đa hàng tháng bởi Công ty | Tất cả trạng thái | Không cho phép sửa |

Chi tiết thêm và sửa:
Người dùng chỉ có thể chỉnh sửa các trường trong nhóm Nhân viên, Kiểu, Khối tính toán, Số ngày trong tháng, Phương pháp tính toán, Số ngày không hưởng lương tối đa, Từ ngày, Cơ sở tính toán, Tỷ lệ đóng góp của Nhân viên và Tỷ lệ đóng góp của Công ty (%) khi chứng từ ở trạng thái Dự thảo. Các trường còn lại không cho phép chỉnh sửa thủ công.

Chi tiết xóa:
Hệ thống cho phép xóa chứng từ Đăng ký Đóng góp từ Lương khi chứng từ ở trạng thái Dự thảo. Khi thực hiện xóa, hệ thống sẽ tự động xóa các bản ghi liên quan trong Lịch sử đóng góp từ lương.

> **Lưu ý:** Hệ thống kiểm tra trùng lặp số đăng ký của nhân viên và thông báo lỗi nếu phát hiện số đăng ký đã tồn tại.

> **Quan trọng:** Hệ thống kiểm tra số tiền đóng góp và không cho phép lưu nếu số tiền vượt quá hoặc thấp hơn mức cơ sở đóng góp tối đa/tối thiểu hoặc vượt quá mức đóng góp của Nhân viên/Công ty.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

*   Đường dẫn mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu: không có
*   Điều kiện chọn dòng: không có
*   Định dạng: không có
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

#### Payroll Contribution Register
*   Đường dẫn mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu: không có
*   Điều kiện chọn dòng: không có
*   Định dạng: không có
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Officer | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý lương và nhóm Nhân viên lương đều có quyền xem, tạo, sửa và xóa bản ghi Đăng ký đóng bảo hiểm. Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Bản ghi Đăng ký đóng bảo hiểm có trường công ty và có quy tắc lọc theo công ty. Các nhóm quyền được kế thừa từ nhau: nhóm Quản lý lương bao gồm quyền của nhóm Nhân viên lương. Các nút như Xác nhận, Hủy, Tạm dừng, Tiếp tục, Thay đổi cơ sở tính toán, Thay đổi tỷ lệ và Đặt lại thành bản thảo được giới hạn theo nhóm. Hệ thống thực hiện tìm kiếm tên vượt phân quyền. [?] Các chức năng khác và quyền hạn cụ thể của từng vai trò chưa xác định.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Lịch sử đóng góp từ lương | Danh sách dòng con của chứng từ | Lịch sử đóng góp từ lương |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-021 | Hệ thống sử dụng tham chiếu cứng đến giao diện phiếu lương để hiển thị thông tin khi người dùng thực hiện hành động xem phiếu lương. | Việc sử dụng tham chiếu cứng có thể gây khó khăn cho việc nâng cấp hệ thống trong tương lai nếu cấu hình giao diện thay đổi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_payroll_contribution_register.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cố ý để đảm bảo hiển thị đúng giao diện mẫu cho phiếu lương. |
| HT-H-022 | Hệ thống sử dụng quyền hệ thống để hiển thị danh sách kết quả tìm kiếm trong chức năng tìm kiếm theo tên. | Hệ thống hiển thị đầy đủ kết quả tìm kiếm cho người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_payroll_contribution_register.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_payroll_contribution_register.md](../../_tech/HCM/hr_payroll_contribution_register.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
