---
title: Dòng chỉnh sửa lương nhập ngoài
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.payroll.payslips.edit.inputs.salary.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Dòng chỉnh sửa lương nhập ngoài

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng nhập liệu dòng lương nhập ngoài
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập dữ liệu vào dòng chỉnh sửa lương nhập ngoài và lưu thông tin vào hệ thống
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Làm thế nào để tạo mới dòng chỉnh sửa lương nhập ngoài?
Cách hỏi khác: -
Cách tạo mới;Các bước tạo mới
Nhấn nút chưa xác định [?] sau khi nhập các thông tin vào các trường chưa xác định [?] tại menu chưa xác định [?].
Xem mục Tạo mới.

#### Khi nào có thể xóa dòng chỉnh sửa lương nhập ngoài?
Cách hỏi khác: -
Điều kiện xóa;Cho phép xóa khi nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng chỉnh sửa lương nhập ngoài: Người dùng nhóm Nhân viên lương được làm gì?
Cách hỏi khác: -
Quyền của Nhân viên lương;Nhóm Nhân viên lương có quyền gì?
Người dùng thuộc nhóm Nhân viên lương được quyền đọc, ghi, tạo và xóa bản ghi tại mẫu dữ liệu liên quan đến nhập liệu dòng lương.
Xem mục Phân quyền.

#### Hệ thống có tự động điền giá trị nào cho dòng chỉnh sửa lương nhập ngoài không?
Cách hỏi khác: -
Giá trị tự động điền;Có trường nào tự điền không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Dòng chỉnh sửa lương nhập ngoài: các trường thông tin có tự động điền không?
Cách hỏi khác: hệ thống có tự điền dữ liệu không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước:
* Trợ giúp
* Cấu trúc lương
* Quy tắc tính lương
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Nhập dữ liệu vào dòng chỉnh sửa lương nhập ngoài.
2. Lưu thông tin vào hệ thống.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới dòng chỉnh sửa lương nhập ngoài.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản nhập dòng chỉnh sửa lương nhập ngoài
Người dùng nhập dữ liệu vào dòng chỉnh sửa lương nhập ngoài và lưu thông tin vào hệ thống.

Các bước thực hiện:
1. Nhập dữ liệu vào dòng chỉnh sửa lương nhập ngoài.
2. Lưu thông tin vào hệ thống.

Kết quả:
- Hệ thống lưu thông tin vào hệ thống.
- Chứng từ không có trường trạng thái.
- Không có phát sinh sang phân hệ khác.
- Không có công thức tính riêng.

Bút toán:
- Không có bút toán Nợ/Có.
- Không có chứng từ được sinh.

Số liệu minh họa:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trợ giúp | Wizard | Chọn trợ giúp từ danh sách. | Tùy chỉnh Xboss |
| Cấu trúc lương | Structure | Chọn cấu trúc lương. | Tùy chỉnh Xboss |
| Quy tắc tính lương | Salary Rule | Chọn quy tắc tính lương. | Tùy chỉnh Xboss |
| Số tiền | Amount | Nhập số tiền. | Tùy chỉnh Xboss |
| Miêu tả | Description | Nhập miêu tả cho dữ liệu nhập. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trợ giúp | Người dùng nhập | - | - | Luôn sửa được |
| Cấu trúc lương | Tự lấy | lấy từ Trợ giúp | - | Luôn sửa được |
| Quy tắc tính lương | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền | Người dùng nhập | - | - | Luôn sửa được |
| Miêu tả | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép chỉnh sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Dòng chỉnh sửa lương nhập ngoài | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dòng chỉnh sửa lương nhập ngoài.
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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền đọc, ghi, tạo và xóa bản ghi tại mẫu dữ liệu liên quan đến nhập liệu dòng lương.

Quyền truy cập được gộp từ các nhóm mà người dùng tham gia. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống không có quy tắc lọc theo công ty và không có trường công ty trên mẫu dữ liệu này.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Vai trò Nhân viên lương có quyền thực hiện các thao tác trên bản ghi liên quan đến nhập liệu dòng lương [?]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-104 | Trường Wizard không có trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng nội bộ cho logic xử lý. |
| HT-NS-105 | Trường Cấu trúc không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md#trường) | Giữ nguyên vì trường này được sử dụng làm điều kiện lọc cho trường Quy tắc lương. |
| HT-NS-106 | Trường Quy luật lương chưa xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các xử lý logic ngầm hoặc trên các view khác chưa được quét. |
| HT-NS-107 | Trường Số tiền không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md](../../_tech/nhan_su_luong/hr_payroll_payslips_edit_inputs_salary_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
