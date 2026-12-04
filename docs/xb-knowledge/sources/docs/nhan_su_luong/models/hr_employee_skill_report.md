---
title: Báo cáo Kỹ năng Nhân viên
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.employee.skill.report
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Báo cáo Kỹ năng Nhân viên

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Báo cáo Kỹ năng Nhân viên
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới báo cáo kỹ năng nhân viên và lưu cập nhật thông tin báo cáo
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Báo cáo Kỹ năng Nhân viên: Có quyền xem báo cáo kỹ năng nhân viên không?
Cách hỏi khác: Có quyền xem báo cáo không; Quyền xem báo cáo.
Người dùng thuộc nhóm Nhân sự có quyền xem báo cáo kỹ năng nhân viên. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem báo cáo kỹ năng cá nhân.
Xem mục Phân quyền.

#### Báo cáo Kỹ năng Nhân viên: Làm thế nào để xem báo cáo kỹ năng nhân viên?
Cách hỏi khác: Xem báo cáo ở đâu; Cách xem báo cáo.
Người dùng xem báo cáo tại mục Phân tích.
Xem mục Báo cáo Kỹ năng Nhân viên.

#### Báo cáo Kỹ năng Nhân viên: Hệ thống có quy định về trạng thái của báo cáo không?
Cách hỏi khác: Báo cáo có trạng thái không; Trạng thái báo cáo.
Báo cáo Kỹ năng Nhân viên không có trạng thái.
Xem mục Quy trình.

#### Báo cáo Kỹ năng Nhân viên: Có thể xóa báo cáo kỹ năng nhân viên không?
Cách hỏi khác: Cách xóa báo cáo; Xóa báo cáo.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Báo cáo Kỹ năng Nhân viên: Ai có quyền xem báo cáo kỹ năng nhân viên?
Cách hỏi khác: Ai được xem báo cáo; Quyền xem báo cáo của ai?
Người dùng thuộc nhóm Nhân sự có quyền xem báo cáo kỹ năng nhân viên. Nhóm Cán bộ kỹ năng có quyền xem báo cáo của nhân viên thuộc cấp quản lý hoặc thuộc phòng ban mà họ quản lý. Xem mục Phân quyền.

#### Báo cáo Kỹ năng Nhân viên: Hệ thống có tự động điền dữ liệu nào không?
Cách hỏi khác: Có tự động điền không; Dữ liệu tự động điền?
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

#### Báo cáo Kỹ năng Nhân viên: Báo cáo này lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu của báo cáo; Báo cáo lấy từ đâu?
Báo cáo lấy dữ liệu từ danh sách Kỹ năng Nhân viên. Xem mục Báo cáo Kỹ năng Nhân viên.

#### Báo cáo Kỹ năng Nhân viên: Làm thế nào để tạo mới báo cáo kỹ năng nhân viên?
Cách hỏi khác: Cách tạo báo cáo; Các bước tạo mới?
Truy cập menu Skills, chọn Passed and Failed và thực hiện tạo mới báo cáo. Nhập các thông tin vào các trường bắt buộc và lưu báo cáo. Xem mục Tạo mới.

#### Báo cáo Kỹ năng Nhân viên: Hệ thống có quy tắc chặn nào không?
Cách hỏi khác: Có quy tắc chặn không; Ràng buộc hệ thống?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu: Employees ‣ Reporting ‣ Skills Inventory.

Các danh mục cần khai báo trước bao gồm:
* Nhân viên
* Công ty
* Phòng ban
* Kỹ năng
* Loại Kỹ năng
* Chức vụ
* Cấp bậc
* Vai trò
* Chức Danh Hiện Hành
* Cấp độ kỹ năng hiện hành
* Cấp độ kỹ năng bắt buộc
* Chức danh kế tiếp
* Cấp độ kỹ năng của chức danh kế tiếp

Số chứng từ: không có.

## Quy trình

Báo cáo Kỹ năng Nhân viên không có trạng thái.

Các bước chính của chức năng:
1. Tạo mới báo cáo kỹ năng nhân viên.
2. Lưu và cập nhật thông tin báo cáo.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Skills.
2. Chọn Passed and Failed.
3. Thực hiện tạo mới báo cáo.
4. Nhập các thông tin vào các trường bắt buộc.
5. Lưu báo cáo.

Kết quả: Hệ thống tạo mới báo cáo Kỹ năng Nhân viên.

### Xác nhận
Chưa xác định [?].

### Hủy
Chưa xác định [?].

### Đảo hoặc điều chỉnh
Chưa xác định [?].

## Kịch bản minh họa

1. Người dùng chọn tạo mới báo cáo kỹ năng nhân viên.
2. Người dùng nhập thông tin báo cáo.
3. Người dùng nhấn Lưu để lưu báo cáo.
4. Hệ thống lưu thông tin báo cáo.

Số liệu minh họa:
- Nhân viên: Nguyễn Văn A
- Kỹ năng: Quản trị hệ thống
- Mức độ: 5
- Ngày báo cáo: 01/01/2024

Trạng thái:
- Báo cáo kỹ năng nhân viên không có trạng thái.

Trường hệ thống tự điền:
- Ngày báo cáo: 01/01/2024 [?]

Chứng từ được sinh:
- Không có chứng từ được sinh.

Bút toán:
- Không có bút toán.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (22 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhân viên | Employee | Chọn nhân viên cần đánh giá. | Chuẩn bị ghi đè |
| Công ty | Company | Chọn công ty quản lý. | Chuẩn bị ghi đè |
| Phòng ban | Department | Chọn phòng ban của nhân viên. | Chuẩn bị ghi đè |
| Kỹ năng | Skill | Chọn kỹ năng cần đánh giá. | Chuẩn bị ghi đè |
| Loại Kỹ năng | Skill Type | Chọn loại kỹ năng. | Chuẩn bị ghi đè |
| Cấp độ Kỹ năng | Skill Level | Mức độ kỹ năng hiện tại của nhân viên. | Chuẩn bị ghi đè |
| Tiến độ cấp độ Kỹ năng | Skill Level Progress | Tiến độ đạt được của cấp độ kỹ năng hiện tại. | Chuẩn bị ghi đè |
| Chức vụ | Job Position | Chọn chức vụ của nhân viên. | Tùy chỉnh Xboss |
| Cấp bậc | Grade | Chọn cấp bậc của nhân viên. | Tùy chỉnh Xboss |
| Vai trò | Role | Chọn vai trò của nhân viên. | Tùy chỉnh Xboss |
| Mong đợi | Expectation | Chọn mức độ mong đợi. | Tùy chỉnh Xboss |
| Chức Danh Hiện Hành | Current Rank | Chọn chức danh hiện hành của nhân viên. | Tùy chỉnh Xboss |
| Cấp độ kỹ năng hiện hành | Current Skill Level | Cấp độ kỹ năng hiện tại của nhân viên. | Tùy chỉnh Xboss |
| Cấp độ kỹ năng bắt buộc | Required Skill Level | Cấp độ kỹ lượng bắt buộc cho chức danh hiện hành. | Tùy chỉnh Xboss |
| Mô tả kỹ năng của chức danh hiện hành | Current Rank Skill Description | Mô tả kỹ năng cho chức danh hiện hành. | Tùy chỉnh Xboss |
| Tiến độ kỹ năng | Skill Progress | Tiến độ kỹ năng hiện tại của nhân viên. | Tùy chỉnh Xboss |
| Tiến độ Kĩ năng bắt buộc | Required Skill Progress | Tiến độ kỹ năng bắt buộc cho chức danh hiện hành. | Tùy chỉnh Xboss |
| Chức danh kế tiếp | Next Rank | Chọn chức danh kế tiếp của nhân viên. | Tùy chỉnh Xboss |
| Cấp độ kỹ năng của chức danh kế tiếp | Next Skill Level | Cấp độ kỹ năng của chức danh kế tiếp. | Tùy chỉnh Xboss |
| Tiến độ cấp độ kỹ năng kế tiếp | Next Skill Level Progress | Tiến độ cấp độ kỹ năng của chức danh kế tiếp. | Tùy chỉnh Xboss |
| Mô tả kỹ năng của chức danh kế tiếp | Next Rank Skill Description | Mô tả kỹ năng cho chức danh kế tiếp. | Tùy chỉnh Xboss |
| Tiến độ kỹ năng kế tiếp | Next Skill Progress | Tiến độ kỹ năng của chức danh kế tiếp. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhân viên | Hệ thống điền | - | - | Không sửa tay |
| Công ty | Hệ thống điền | - | - | Không sửa tay |
| Phòng ban | Hệ thống điền | - | - | Không sửa tay |
| Kỹ năng | Hệ thống điền | - | - | Không sửa tay |
| Loại Kỹ năng | Hệ thống điền | - | - | Không sửa tay |
| Cấp độ Kỹ năng | Hệ thống điền | - | - | Không sửa tay |
| Tiến độ cấp độ Kỹ năng | Hệ thống điền | - | - | Không sửa tay |
| Chức vụ | Hệ thống điền | - | - | Không sửa tay |
| Cấp bậc | Hệ thống điền | - | - | Không sửa tay |
| Vai trò | Hệ thống điền | - | - | Không sửa tay |
| Mong đợi | Hệ thống điền | - | - | Không sửa tay |
| Chức Danh Hiện Hành | Hệ thống điền | - | - | Không sửa tay |
| Cấp độ kỹ năng hiện hành | Hệ thống điền | - | - | Không sửa tay |
| Cấp độ kỹ năng bắt buộc | Hệ thống điền | - | - | Không sửa tay |
| Mô tả kỹ năng của chức danh hiện hành | Hệ thống điền | - | - | Không sửa tay |
| Tiến độ kỹ năng | Hệ thống điền | - | - | Không sửa tay |
| Tiến độ Kĩ năng bắt buộc | Hệ thống điền | - | - | Không sửa tay |
| Chức danh kế tiếp | Hệ thống điền | - | - | Không sửa tay |
| Cấp độ kỹ năng của chức danh kế tiếp | Hệ thống điền | - | - | Không sửa tay |
| Tiến độ cấp độ kỹ năng kế tiếp | Hệ thống điền | - | - | Không sửa tay |
| Mô tả kỹ năng của chức danh kế tiếp | Hệ thống điền | - | - | Không sửa tay |
| Tiến độ kỹ năng kế tiếp | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Mong đợi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bắt buộc | Yêu cầu bắt buộc |
| Có thì tốt hơn | Thông tin bổ sung |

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

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Nhân viên | Không sửa tay | Không |
| Công ty | Không sửa tay | Không |
| Phòng ban | Không sửa tay | Không |
| Kỹ năng | Không sửa tay | Không |
| Loại Kỹ năng | Không sửa tay | Không |
| Cấp độ Kỹ năng | Không sửa tay | Không |
| Tiến độ cấp độ Kỹ năng | Không sửa tay | Không |
| Chức vụ | Không sửa tay | Không |
| Cấp bậc | Không sửa tay | Không |
| Vai trò | Không sửa tay | Không |
| Mong đợi | Không sửa tay | Không |
| Chức Danh Hiện Hành | Không sửa tay | Không |
| Cấp độ kỹ năng hiện hành | Không sửa tay | Không |
| Cấp độ kỹ năng bắt buộc | Không sửa tay | Không |
| Mô tả kỹ năng của chức danh hiện hành | Không sửa tay | Không |
| Tiến độ kỹ năng | Không sửa tay | Không |
| Tiến độ Kĩ năng bắt buộc | Không sửa tay | Không |
| Chức danh kế tiếp | Không sửa tay | Không |
| Cấp độ kỹ năng của chức danh kế tiếp | Không sửa tay | Không |
| Tiến độ cấp độ kỹ năng kế tiếp | Không sửa tay | Không |
| Mô tả kỹ năng của chức danh kế tiếp | Không sửa tay | Không |
| Tiến độ kỹ năng kế tiếp | Không sửa tay | Không |

Chi tiết thêm/xóa:
- Hệ thống chưa xác định [?] khả năng thêm hoặc xóa dữ liệu.
- Hệ thống chưa xác định [?] trạng thái cho phép xóa chứng từ Báo cáo Kỹ năng Nhân viên.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo Kỹ năng Nhân viên

Truy cập và quyền xem
Người dùng xem báo cáo tại mục Phân tích. Quyền xem báo cáo chưa xác định [?].

Tham số lọc
Tham số lọc chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ danh sách Kỹ năng Nhân viên. Điều kiện chọn dòng chưa xác định [?].

Định dạng và khổ giấy
Định dạng báo cáo chưa xác định [?]. Khổ giấy chưa xác định [?].

Cách thức in
Báo cáo hiển thị dưới dạng Cây và Bảng xoay. Cách thức in chưa xác định [?].

Ngôn ngữ in
Ngôn ngữ in chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer: Manage all employees | có | - | - | - |
| user | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do hệ thống có trường công ty và quy tắc lọc theo công ty.
Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng. Quy tắc lọc toàn cục áp dụng cho mọi người và phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.
Người dùng thuộc nhóm Nhân sự có quyền xem báo cáo kỹ năng nhân viên. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem báo cáo kỹ năng cá nhân.
Nhóm Nhân sự có quyền xem toàn bộ báo cáo kỹ năng.
Nhóm Cán bộ kỹ năng có quyền xem báo cáo của nhân viên thuộc cấp quản lý hoặc thuộc phòng ban mà họ quản lý.
Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng.
Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ quản trị.
Vai trò của các nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_employee_skill_report.md](../../_tech/nhan_su_luong/hr_employee_skill_report.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
