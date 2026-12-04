---
title: Kỳ lương nhập ngoài
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.input.salary.period
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Kỳ lương nhập ngoài

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Kỳ lương nhập ngoài dùng để nhập dữ liệu kỳ lương từ nguồn bên ngoài vào hệ thống.
- [Ai thao tác](#phân-quyền): Nhân viên lương
- [Quy trình](#quy-trình): Nhập dữ liệu kỳ lương từ nguồn bên ngoài vào hệ thống rồi kiểm tra đối soát và lưu trữ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Tạo, Lưu
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Chu kỳ nếu không bắt đầu vào ngày đầu tiên của tháng.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kỳ lương nhập ngoài: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường tự động điền; thông tin mặc định khi tạo
Hệ thống tự động điền Năm, Tháng và Công ty khi tạo mới.
Xem mục Giá trị tự động điền.

#### Kỳ lương nhập ngoài: Các trường nào được hệ thống tự động cập nhật khi lưu?
Cách hỏi khác: Cập nhật khi lưu; tự động điền khi lưu
Hệ thống tự động cập nhật các trường Chu kỳ, Kiểu cấu trúc lương và Cấu trúc lương khi lưu.
Xem mục Giá trị tự động điền.

#### Kỳ lương nhập ngoài: Có thể sửa hoặc xóa chứng từ này không?
Cách hỏi khác: Cho phép sửa xóa không; quyền chỉnh sửa
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### Kỳ lương nhập ngoài: Trường Công ty có tự động điền không?
Cách hỏi khác: Công ty có tự động điền không?; Trường Công ty lấy từ đâu?
Khi tạo mới, hệ thống tự động tính giá trị cho trường Công ty. Xem mục Giá trị tự động điền.

#### Kỳ lương nhập ngoài: Ai có quyền xem và tạo dữ liệu này?
Cách hỏi khác: Ai được phép tạo kỳ lương nhập ngoài?; Quyền hạn của nhóm Nhân viên lương là gì?
Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa dữ liệu của Kỳ nhập lương. Hệ thống áp dụng quy tắc lọc để chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Xem mục Phân quyền.

#### Kỳ lương nhập ngoài: Có thể sửa dữ liệu sau khi lưu không?
Cách hỏi khác: Các trường có cho phép chỉnh sửa không?; Sau khi lưu có sửa được không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Kỳ lương nhập ngoài: Hệ thống có báo lỗi gì khi lưu không?
Cách hỏi khác: Lưu thay đổi chu kỳ bị báo lỗi gì?; Có quy tắc chặn nào khi lưu không?
Hệ thống báo lỗi "The period must start on the first day of the month." nếu người dùng lưu thay đổi Chu kỳ không đúng quy định. Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Payroll ‣ Payslips ‣ Employee Inputs Salary Period để thực hiện các thiết lập.

Các danh mục cần khai báo trước bao gồm:
*   Tiền tệ
*   Công ty
*   Kiểu cấu trúc lương
*   Cấu trúc lương
*   Lương nhập ngoài

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Nhập dữ liệu kỳ lương từ nguồn bên ngoài vào hệ thống.
2. Kiểm tra và đối soát dữ liệu nhập vào.
3. Lưu trữ và quản lý dữ liệu kỳ lương.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Kỳ lương nhập ngoài

1. Chọn menu Kỳ lương nhập ngoài.
2. Nhấn nút Tạo.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Năm
   - Tháng
   - Công ty
   - Kiểu cấu trúc lương
   - Cấu trúc lương
   - Lương nhập ngoài
4. Nhấn nút Lưu.

Kết quả: Hệ thống tạo mới bản ghi Kỳ lương nhập ngoài với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản nhập dữ liệu kỳ lương từ nguồn bên ngoài

1. Nhập dữ liệu kỳ lương từ nguồn bên ngoài vào hệ thống.
2. Kiểm tra và đối soát dữ liệu nhập vào.
3. Lưu trữ và quản lý dữ liệu kỳ lương.

Số liệu minh họa:
- Tổng lương: 10.000.000
- Thuế thu nhập cá nhân: 500.000
- Bảo hiểm bắt buộc: 1.000.000

Các bước thực hiện:
1. Nhập dữ liệu kỳ lương từ nguồn bên ngoài vào hệ thống.
2. Kiểm tra và đối soát dữ liệu nhập vào.
3. Lưu trữ và quản lý dữ liệu kỳ lương.

Trạng thái hệ thống:
Chứng từ này không có trường trạng thái.

Trường hệ thống tự điền:
Chưa xác định [?].

Chứng từ được sinh:
Chưa xác định [?].

Bút toán:
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (10 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của bản ghi. | Tùy chỉnh Xboss |
| Năm | Year | Chọn năm của bản ghi. | Tùy chỉnh Xboss |
| Tháng | Month | Chọn tháng của bản ghi. | Tùy chỉnh Xboss |
| Chu kỳ | Period | Chọn chu kỳ của bản ghi. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Kiểu cấu trúc lương | Salary Structure Type | Chọn kiểu cấu trúc lương. | Tùy chỉnh Xboss |
| Cấu trúc lương | Salary Structure | Chọn cấu trúc lương áp dụng. | Tùy chỉnh Xboss |
| Lương nhập ngoài | Input Salary | Chọn quy tắc tính lương nhập ngoài. | Tùy chỉnh Xboss |
| Dòng | Lines | Nhập các dòng dữ liệu chi tiết. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Năm | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Tháng | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Chu kỳ | Tự tính | tự tính từ Năm, Tháng (có lưu) | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Kiểu cấu trúc lương | Tự tính | tự tính từ Công ty (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Cấu trúc lương | Tự tính | tự tính từ Kiểu cấu trúc lương (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Lương nhập ngoài | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Dòng | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Tháng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tháng 1 | - |
| Tháng 2 | - |
| Tháng 3 | - |
| Tháng 4 | - |
| Tháng 5 | - |
| Tháng 6 | - |
| Tháng 7 | - |
| Tháng 8 | - |
| Tháng 9 | - |
| Tháng 10 | - |
| Tháng 11 | - |
| Tháng 12 | - |

## Giá trị tự động điền

Lúc tạo mới:
- Năm: mặc định tính lúc tạo mới [Code]
- Tháng: mặc định tính lúc tạo mới [Code]
- Công ty: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Chu kỳ, Kiểu cấu trúc lương, Cấu trúc lương

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Chu kỳ | "The period must start on the first day of the month." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tất cả các trường | Chưa xác định [?] | Chưa xác định [?] |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm dòng | Chưa xác định [?] |
| Xóa dòng | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

> **Lưu ý:** Hệ thống yêu cầu kỳ lương phải bắt đầu vào ngày đầu tiên của tháng.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa dữ liệu của Kỳ nhập lương.

Quy tắc lọc bản ghi áp dụng cho mọi người thuộc nhóm Nhân viên lương, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và quy tắc lọc. Đối với các quy tắc lọc toàn cục, hệ thống yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Vì hệ thống có trường Công ty và quy tắc lọc theo công ty, dữ liệu được tách biệt giữa các đơn vị. Các chức năng và menu liên quan đến Kỳ nhập lương được hiển thị dựa trên quyền của nhóm Nhân viên lương. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ quản trị.

Vai trò của nhóm Nhân viên lương bao gồm các quyền của nhóm Trưởng nhóm lương, nhóm Nhân viên và nhóm Quản lý hợp đồng nhân viên. Các quyền cụ thể của từng vai trò chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng | Danh sách dòng con của chứng từ | Lương nhập ngoài |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_input_salary_period.md](../../_tech/HCM/hr_input_salary_period.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
