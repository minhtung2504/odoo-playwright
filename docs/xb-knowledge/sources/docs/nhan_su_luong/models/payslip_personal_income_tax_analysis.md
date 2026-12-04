---
title: Phân tích Thuế thu nhập cá nhân
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: payslip.personal.income.tax.analysis
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Phân tích Thuế thu nhập cá nhân

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Phân tích Thuế thu nhập cá nhân
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Dự thảo sang Đã xác nhận
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phân tích Thuế thu nhập cá nhân: Tôi có thể xóa chứng từ ở trạng thái Đã xác nhận không?
Cách hỏi khác: Xóa chứng từ Đã xác nhận như thế nào?; Có xóa được chứng từ đã xác nhận không?
Người dùng không thể xóa chứng từ ở trạng thái Đã xác nhận. Hệ thống chỉ cho phép xóa chứng từ ở trạng thái Dự thảo.
Xem mục Sửa và xóa theo trạng thái.

#### Phân tích Thuế thu nhập cá nhân: Làm thế nào để tạo mới chứng từ Phân tích Thuế thu nhập cá nhân?
Cách hỏi khác: Cách tạo mới chứng từ; Các bước tạo mới Phân tích Thuế thu nhập cá nhân?
Người dùng truy cập menu Personal Income Tax Analysis, thực hiện tạo mới chứng từ và nhập các thông tin bắt buộc trước khi lưu. Hệ thống tạo mới chứng từ Phân tích Thuế thu nhập cá nhân.
Xem mục Tạo mới.

#### Phân tích Thuế thu nhập cá nhân: Có thể xóa chứng từ khi nó đã được xác nhận không?
Cách hỏi khác: Xóa chứng từ đã xác nhận; xóa dữ liệu đã xác nhận
Người dùng không thể xóa chứng từ ở trạng thái Đã xác nhận. Người dùng chỉ có thể xóa chứng từ ở trạng thái Dự thảo.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Truy cập vào menu Payroll ‣ Reporting ‣ Personal Income Tax Analysis để thực hiện cấu hình.

Các danh mục cần khai báo trước bao gồm:
* Nhân viên
* Quy tắc Thuế TNCN
* Phiếu lương
* Thuế Luỹ tiến
* Công ty

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Dự thảo -> Đã xác nhận

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Dự thảo | Đã xác nhận | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Personal Income Tax Analysis.
2. Thực hiện tạo mới chứng từ.
3. Nhập các thông tin bắt buộc.
4. Lưu chứng từ.

Kết quả: Hệ thống tạo mới chứng từ Phân tích Thuế thu nhập cá nhân.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản Phân tích Thuế thu nhập cá nhân

Người dùng tạo bản ghi Phân tích Thuế thu nhập cá nhân ở trạng thái Dự thảo. Hệ thống chưa xác định [?] nút hoặc hành động để chuyển sang trạng thái Đã xác nhận. Hệ thống chưa xác định [?] ai là người thực hiện và điều kiện để chuyển trạng thái.

Hệ thống chưa xác định [?] các trường tự động điền, các chứng từ được sinh và các bút toán Nợ/Có cho kịch bản này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (14 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhân viên | Employee | Chọn nhân viên nhận lương. | Tùy chỉnh Xboss |
| Mã số Thẻ | Badge ID | Nhập mã số thẻ. | Tùy chỉnh Xboss |
| Chính sách thuế | Tax Policy | Chọn chính sách thuế. | Tùy chỉnh Xboss |
| Cơ sở tính thuế | Tax Computation Base | Nhập cơ sở tính thuế. | Tùy chỉnh Xboss |
| Thu nhập bị tính thuế | Taxed Income | Nhập thu nhập bị tính thuế. | Tùy chỉnh Xboss |
| Thuế suất trung bình (%) | Average Rate (%) | Nhập thuế suất trung bình. | Tùy chỉnh Xboss |
| Giá trị Thuế | Tax Amount | Nhập giá trị thuế. | Tùy chỉnh Xboss |
| Lương tổng | Gross Salary | Nhập lương tổng. | Tùy chỉnh Xboss |
| Quy tắc Thuế TNCN | Personal Tax Rule | Chọn quy tắc thuế TNCN. | Tùy chỉnh Xboss |
| Phiếu lương | Payslip | Nhập phiếu lương. | Tùy chỉnh Xboss |
| Thuế Luỹ tiến | Tax Escalation | Nhập quy tắc thuế lũy tiến. | Tùy chỉnh Xboss |
| Ngày | Date | Chọn ngày. | Tùy chỉnh Xboss |
| Tình trạng | Status | Chọn tình trạng. | Tùy chỉnh Xboss |
| Công ty | Company | Nhập công ty. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhân viên | Hệ thống điền | - | - | Không sửa tay |
| Mã số Thẻ | Hệ thống điền | - | - | Không sửa tay |
| Chính sách thuế | Hệ thống điền | - | - | Không sửa tay |
| Cơ sở tính thuế | Hệ thống điền | - | - | Không sửa tay |
| Thu nhập bị tính thuế | Hệ thống điền | - | - | Không sửa tay |
| Thuế suất trung bình (%) | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Giá trị Thuế | Hệ thống điền | - | - | Không sửa tay |
| Lương tổng | Hệ thống điền | - | - | Không sửa tay |
| Quy tắc Thuế TNCN | Hệ thống điền | - | - | Không sửa tay |
| Phiếu lương | Hệ thống điền | - | - | Không sửa tay |
| Thuế Luỹ tiến | Hệ thống điền | - | - | Không sửa tay |
| Ngày | Hệ thống điền | - | - | Không sửa tay |
| Tình trạng | Hệ thống điền | - | - | Không sửa tay |
| Công ty | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Tình trạng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | Chứng từ chưa được phê duyệt |
| Đã xác nhận | Chứng từ đã được phê duyệt |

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

| Nhóm trường | Trạng thái Dự thảo | Trạng thái Đã xác nhận |
| :--- | :--- | :--- |
| Nhân viên | Cho phép sửa | Không cho phép sửa |
| Mã số Thẻ | Cho phép sửa | Không cho phép sửa |
| Chính sách thuế | Cho phép sửa | Không cho phép sửa |
| Cơ sở tính thuế | Cho phép sửa | Không cho phép sửa |
| Thu nhập bị tính thuế | Cho phép sửa | Không cho phép sửa |
| Thuế suất trung bình (%) | Cho phép sửa | Không cho phép sửa |
| Giá trị Thuế | Cho phép sửa | Không cho phép sửa |
| Lương tổng | Cho phép sửa | Không cho phép sửa |
| Quy tắc Thuế TNCN | Cho phép sửa | Không cho phép sửa |
| Phiếu lương | Cho phép sửa | Không cho phép sửa |
| Thuế Luỹ tiến | Cho phép sửa | Không cho phép sửa |
| Ngày | Cho phép sửa | Không cho phép sửa |
| Tình trạng | Cho phép sửa | Không cho phép sửa |
| Công ty | Cho phép sửa | Không cho phép sửa |

Người dùng có thể thêm mới chứng từ ở bất kỳ trạng thái nào.
Người dùng có thể xóa chứng từ ở trạng thái Dự thảo.
Người dùng không thể xóa chứng từ ở trạng thái Đã xác nhận.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [?]

### Phân tích Thuế thu nhập cá nhân

Truy cập và quyền xem
Không có.

Tham số lọc
Không có.

Nguồn dữ liệu và điều kiện chọn dòng
Không có.

Định dạng và khổ giấy
Không có.

In nhiều bản ghi
Không có.

Ngôn ngữ in
Không có.

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ quyền nhóm; người dùng thuộc nhiều nhóm sẽ có quyền tổng hợp của các nhóm đó. Quy tắc lọc bản ghi áp dụng cho mọi người nếu không thuộc nhóm nào, hoặc áp dụng cho nhóm cụ thể nếu có quy định. Với các quy tắc không thuộc nhóm, hệ thống yêu cầu thỏa mãn đồng thời tất cả điều kiện; với quy tắc theo nhóm, người dùng chỉ cần thỏa mãn một trong các quy tắc của nhóm mình.

Hệ thống hỗ trợ đa công ty với trường công ty và quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Người dùng thuộc nhóm Nhân viên chỉ xem được dữ liệu cá nhân của chính mình.
Người dùng thuộc nhóm Trưởng nhóm xem được dữ liệu của nhân viên cấp dưới và quản lý bộ phận.
Người dùng thuộc nhóm Nhân viên tính lương xem được toàn bộ dữ liệu phân tích thuế thu nhập cá nhân.
Người dùng thuộc nhóm Quản trị viên có quyền truy cập toàn bộ dữ liệu.

> **Lưu ý:** Các quyền hạn cụ thể của từng vai trò chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-113 | Trường Thu nhập chịu thuế không xuất hiện trên giao diện báo cáo. | Người dùng không thể xem dữ liệu Thu nhập chịu thuế trên báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/payslip_personal_income_tax_analysis.md#trường) | Giữ nguyên vì trường này được định nghĩa trong truy vấn SQL để phục vụ việc tính toán hoặc xử lý dữ liệu nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/payslip_personal_income_tax_analysis.md](../../_tech/nhan_su_luong/payslip_personal_income_tax_analysis.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
