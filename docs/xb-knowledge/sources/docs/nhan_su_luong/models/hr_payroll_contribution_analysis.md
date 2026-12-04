---
title: Phân tích Đóng góp từ Lương
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.payroll.contribution.analysis
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Phân tích Đóng góp từ Lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Phân tích Đóng góp từ Lương
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp đến Đã xác nhận đến Tạm dừng đến Tái tham gia đến Đã đóng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phân tích Đóng góp từ Lương: Tại sao không thể xóa chứng từ?
Cách hỏi khác: Không xóa được chứng từ; Tại sao không cho xóa
Chứng từ không thể xóa ở bất kỳ trạng thái nào.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Đóng góp từ Lương: Tại sao không thể thêm hoặc xóa chứng từ?
Cách hỏi khác: Không thêm được chứng từ; Không xóa được chứng từ
Chứng từ không thể thêm hoặc xóa ở bất kỳ trạng thái nào.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Đóng góp từ Lương: Có thể sửa dữ liệu khi chứng từ ở trạng thái Đã đóng không?
Cách hỏi khác: Trạng thái Đã đóng có sửa được không; Sửa khi Đã đóng
Không sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Đóng góp từ Lương: Có thể sửa dữ liệu khi chứng từ ở trạng thái Tạm dừng không?
Cách hỏi khác: Trạng thái Tạm dừng có sửa được không; Sửa khi Tạm dừng
Không sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Đóng góp từ Lương: Có thể sửa dữ liệu khi chứng từ ở trạng thái Tái tham gia không?
Cách hỏi khác: Trạng thái Tái tham gia có sửa được không; Sửa khi Tái tham gia
Không sửa tay.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Đóng góp từ Lương: Các trạng thái của chứng từ này là gì?
Cách hỏi khác: các trạng thái của chứng từ; trạng thái chứng từ?
Chứng từ có các trạng thái: Nháp, Đã xác nhận, Tạm dừng, Tái tham gia, Đã đóng.
Xem mục Quy trình.

#### Phân tích Đóng góp từ Lương: Có thể sửa đổi thông tin khi chứng từ ở trạng thái Đã xác nhận không?
Cách hỏi khác: sửa chứng từ đã xác nhận; chỉnh sửa trạng thái đã xác nhận?
Nhân viên không thể sửa đổi ở bất kỳ trạng thái nào. Chứng từ không thể thêm hoặc xóa ở bất kỳ trạng thái nào.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Đóng góp từ Lương: Có trường nào tự động điền không?
Cách hỏi khác: trường tự động điền; có tự động điền không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Phân tích Đóng góp từ Lương: Các danh mục cần khai báo trước là gì?
Cách hỏi khác: cần khai báo gì trước?; danh mục cần khai báo?
Các danh mục cần khai báo gồm: Đăng ký Đóng góp từ Lương, Kiểu Đăng ký Đóng góp từ Lương, Đóng góp bởi Nhân viên, Công ty Đóng góp, Nhân viên.
Xem mục Cấu hình trước khi dùng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Payroll ‣ Reporting ‣ Payroll Conrtibution Analysis.

Các danh mục cần khai báo trước:
*   Đăng ký Đóng góp từ Lương
*   Kiểu Đăng ký Đóng góp từ Lương
*   Đóng góp bởi Nhân viên
*   Công ty Đóng góp
*   Nhân viên

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã xác nhận -> Tạm dừng -> Tái tham gia -> Đã đóng

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã xác nhận | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đã xác nhận | Tạm dừng | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Tạm dừng | Tái tham gia | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Tạm dừng | Đã đóng | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đã xác nhận | Đã đóng | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Payroll Conrtibution Analysis.
2. Thực hiện tạo mới chứng từ Phân tích Đóng góp từ Lương.
3. Hệ thống chưa xác định các trường bắt buộc và nút bấm cần thiết để hoàn tất việc tạo mới [?].
4. Hệ thống chưa xác định các bước và kết quả sau khi tạo mới [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản Phân tích Đóng góp từ Lương

Hệ thống hiện chưa xác định các nút bấm, người thực hiện hoặc điều kiện để chuyển đổi giữa các trạng thái Nháp, Đã xác nhận, Tạm dừng, Tái tham gia và Đã đóng [?].

Do dữ kiện chưa xác định các bước chuyển trạng thái và công thức tính, kịch bản nghiệp vụ không thể thiết lập.

Hệ thống chưa xác định các trường tự động điền, chứng từ phát sinh hoặc bút toán Nợ/Có cho quy trình này [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đến ngày | Date To | Chọn ngày kết thúc. | Tùy chỉnh Xboss |
| Từ ngày | Date From | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Đăng ký Đóng góp từ Lương | Payroll Contribution Register | Chọn đăng ký đóng góp từ lương. | Tùy chỉnh Xboss |
| Kiểu Đăng ký Đóng góp từ Lương | Payroll Contribution Register Type | Chọn loại đóng góp từ lương. | Tùy chỉnh Xboss |
| Đóng góp bởi Nhân viên | Employee Contribution | Chọn bản ghi đóng góp của nhân viên. | Tùy chỉnh Xboss |
| Công ty Đóng góp | Company Contribution | - | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên. | Tùy chỉnh Xboss |
| Trạng thái | State | Xem trạng thái bản ghi. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đến ngày | Người dùng nhập | - | - | Luôn sửa được |
| Từ ngày | Người dùng nhập | - | - | Luôn sửa được |
| Đăng ký Đóng góp từ Lương | Người dùng nhập | - | - | Luôn sửa được |
| Kiểu Đăng ký Đóng góp từ Lương | Người dùng nhập | - | - | Luôn sửa được |
| Đóng góp bởi Nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Công ty Đóng góp | Người dùng nhập | - | - | Luôn sửa được |
| Nhân viên | Hệ thống điền | - | - | Không sửa tay |
| Trạng thái | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã xác nhận | - |
| Tạm dừng | Chứng từ bị tạm dừng |
| Tái tham gia | Chứng từ được tái tham gia |
| Đã đóng | Nhận diện chứng từ đã đóng |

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

| Nhóm trường | Đã xác nhận | Tạm dừng | Tái tham gia | Đã đóng |
| - | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |

Nhân viên không thể sửa đổi ở bất kỳ trạng thái nào.

Chứng từ không thể thêm hoặc xóa ở bất kỳ trạng thái nào.

Chứng từ không thể xóa ở bất kỳ trạng thái nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mở tại: không có
Ai xem được: không có
Tham số lọc: không có
Nguồn dữ liệu: không có
Điều kiện chọn dòng: không có
Định dạng: không có
Khổ giấy: không có
In nhiều bản ghi ra một tài liệu hay gộp: không có
Ngôn ngữ in: không có
Có lưu bản in thành tệp đính kèm không: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Officer | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương có quyền xem dữ liệu của mẫu Phân tích đóng góp lương.

Quyền truy cập được gộp từ các nhóm mà người dùng tham gia; trong đó quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các nhóm. Hệ thống không có quy tắc lọc theo công ty và không có trường công ty trên mẫu dữ liệu này. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền.

Vai trò Nhân viên lương có quyền xem dữ liệu [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_contribution_analysis.md](../../_tech/nhan_su_luong/hr_payroll_contribution_analysis.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
