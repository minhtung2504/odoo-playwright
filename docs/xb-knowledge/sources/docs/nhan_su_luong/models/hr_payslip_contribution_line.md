---
title: Dòng đóng góp phiếu lương
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.payslip.contribution.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Dòng đóng góp phiếu lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới dòng đóng góp phiếu lương, lưu và xác nhận thông tin đóng góp, cập nhật dữ liệu đóng góp vào phiếu lương.
- [Trường và công thức chính](#công-thức-tính): Cơ sở đóng góp bằng Giá trị tại Lịch sử đóng góp từ lương chuyển đổi sang Tiền tệ của Phiếu lương tại ngày Đến ngày.
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng đóng góp phiếu lương: Hệ thống tự động điền giá trị nào khi tạo mới dòng đóng góp?
Cách hỏi khác: Khi tạo mới có gì tự động; Tạo mới tự điền gì?
Hệ thống mặc định Số ngày trong tháng là Cố định 28 ngày và tự tính giá trị này.
Xem mục Giá trị tự động điền.

#### Dòng đóng góp phiếu lương: Các trường nào không cho phép chỉnh sửa thủ công?
Cách hỏi khác: Trường nào không sửa được; Những trường nào bị khóa?
Các trường trong mục Dòng đóng góp phiếu lương không thể chỉnh sửa thủ công. Hệ thống tự động tính toán hoặc lấy dữ liệu cho trường Company.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng đóng góp phiếu lương: Hệ thống lấy dữ liệu cho trường Công ty như thế nào?
Cách hỏi khác: Công ty lấy từ đâu?
Hệ thống tự động lấy dữ liệu cho trường Company.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng đóng góp phiếu lương: Cơ sở đóng góp được tính toán như thế nào?
Cách hỏi khác: Cách tính cơ sở đóng góp; Công thức cơ sở đóng góp?
Cơ sở đóng góp bằng Giá trị tại Lịch sử đóng góp từ lương chuyển đổi sang Tiền tệ của Phiếu lương tại ngày Đến ngày.
Ví dụ: Nếu Giá trị tại Lịch sử đóng góp từ lương là 1000 và tỷ giá tại ngày Đến ngày là 15000, hệ thống sẽ chuyển đổi giá trị này sang Tiền tệ của Phiếu lương.
Xem mục Công thức tính.

#### Dòng đóng góp phiếu lương: Tổng số ngày không hưởng lương được tính như thế nào?
Cách hỏi khác: Cách tính tổng ngày không hưởng lương; Công thức tổng ngày không hưởng lương?
Tổng số ngày không hưởng lương bằng Tổng số ngày không hưởng lương của Phiếu lương.
Nếu không có Phiếu lương, Tổng số ngày không hưởng lương bằng 0.
Xem mục Công thức tính.

#### Dòng đóng góp phiếu lương: Hệ thống tự động cập nhật những trường nào khi lưu?
Cách hỏi khác: Lưu thì cập nhật gì?
Hệ thống tự động cập nhật các trường: Số ngày trong tháng, Tháng, Năm, Cơ sở đóng góp, Đóng góp bởi Nhân viên, Công ty Đóng góp, Khối tính toán, Tổng số ngày không hưởng lương.
Xem mục Giá trị tự động điền.

#### Dòng đóng góp phiếu lương: Số ngày trong tháng được lấy từ đâu?
Cách hỏi khác: Số ngày trong tháng tự động điền từ đâu; Cách lấy số ngày trong tháng
Khi tạo mới, Số ngày trong tháng mặc định là Cố định 28 ngày và hệ thống tự tính. Khi lưu, hệ thống sẽ cập nhật giá trị cho trường này.
Xem mục Giá trị tự động điền.

#### Dòng đóng góp phiếu lương: Tổng số ngày không hưởng lương tính như thế nào?
Cách hỏi khác: Cách tính tổng số ngày không hưởng lương; Tổng số ngày không hưởng lương tính thế nào
Tổng số ngày không hưởng lương bằng Tổng số ngày không hưởng lương của Phiếu lương. Nếu không có Phiếu lương, Tổng số ngày không hưởng lương bằng 0.
Xem mục Công thức tính.

#### Dòng đóng góp phiếu lương: Các trường nào không thể chỉnh sửa thủ công?
Cách hỏi khác: Trường nào không cho sửa; Những trường nào bị khóa chỉnh sửa
Các trường Lịch sử đóng góp từ lương, Từ ngày, Đến ngày và Company không thể chỉnh sửa thủ công. Hệ thống tự động tính toán hoặc lấy dữ liệu cho trường Company.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng đóng góp phiếu lương: Ai có quyền thực hiện các thao tác trên dòng đóng góp lương?
Cách hỏi khác: Ai được quyền chỉnh sửa đóng góp lương; Phân quyền đóng góp lương
Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, chỉnh sửa và xóa các dòng đóng góp lương. Hệ thống kiểm tra quyền truy cập dựa trên các nhóm quyền được gán cho người dùng.
Xem mục Phân quyền.

#### Dòng đóng góp phiếu lương: Các trường nào được cập nhật khi lưu chứng từ?
Cách hỏi khác: Lưu xong thì trường nào tự cập nhật; Các trường tự động cập nhật khi lưu
Khi lưu, hệ thống tự động cập nhật các trường: Số ngày trong tháng, Tháng, Năm, Cơ sở đóng góp, Đóng góp bởi Nhân viên, Công ty Đóng góp, Khối tính toán, Tổng số ngày không hưởng lương.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

Các danh mục cần khai báo trước:
*   Lịch sử đóng góp từ lương
*   Kiểu
*   Phiếu lương
*   Tiền tệ
*   Company

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới dòng đóng góp phiếu lương.
- Lưu và xác nhận thông tin đóng góp.
- Cập nhật dữ liệu đóng góp vào phiếu lương.

## Hướng dẫn thao tác

Chưa xác định [?] các bước thực hiện và các trường bắt buộc cho tác vụ này.

## Kịch bản minh họa

Người dùng tạo mới dòng đóng góp phiếu lương với các thông tin sau:
- Ngày Từ ngày: 01/01/2024
- Ngày Đến ngày: 31/01/2024
- Giá trị tại Lịch sử đóng góp: 10.000.000 (số liệu minh họa)
- Quy định đóng góp từ lương có Số ngày trong tháng là 30 (số liệu minh họa)
- Phiếu lương có Tổng số ngày không hưởng lương là 0 (số liệu minh họa)

Hệ thống tự động tính toán các trường sau:
- Cơ sở đóng góp: 10.000.000 (lấy từ Giá trị tại Lịch sử đóng góp chuyển đổi sang Tiền tệ của Phiếu lương tại ngày 31/01/2024).
- Số ngày trong tháng: 30.
- Tổng số ngày không hưởng lương: 0.
- Tháng: 1.
- Năm: 2024.
- Tháng/Năm: 01/2024.
- Khối tính toán: Lấy từ Quy định đóng góp từ lương.

Hệ thống cập nhật dữ liệu đóng góp vào phiếu lương. Chứng từ được sinh ra và ghi nhận bút toán:
- Nợ: Tài khoản lấy từ trường Tài khoản đóng góp (chưa xác định [?]).
- Có: Tài khoản lấy từ trường Tài khoản đóng góp (chưa xác định [?]).

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (20 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Lịch sử đóng góp từ lương | Payroll Contribution History | Lưu trữ lịch sử đóng góp từ lương. | Tùy chỉnh Xboss |
| Kiểu | Type Id | Xác định loại đóng góp. | Tùy chỉnh Xboss |
| Mã | Code | Nhập mã định danh. | Tùy chỉnh Xboss |
| Phiếu lương | Payslip | Liên kết với phiếu lương. | Tùy chỉnh Xboss |
| Từ ngày | Date From | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Đến ngày | Date To | Chọn ngày kết thúc. | Tùy chỉnh Xboss |
| Tháng | Month | Nhập tháng. | Tùy chỉnh Xboss |
| Năm | Year | Nhập năm. | Tùy chỉnh Xboss |
| Tháng/Năm | Month/Year | Hiển thị tháng/năm. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Cơ sở đóng góp | Contribution Base | Nhập cơ sở đóng góp. | Tùy chỉnh Xboss |
| Tỷ lệ đóng góp của Nhân viên (%) | Employee Contrib Rate | Nhập tỷ lệ đóng góp của nhân viên. | Tùy chỉnh Xboss |
| Đóng góp bởi Nhân viên | Employee Contribution | Tính toán đóng góp của nhân viên. | Tùy chỉnh Xboss |
| Tỷ lệ đóng góp của Công ty (%) | Company Contrib Rate | Nhập tỷ lệ đóng góp của công ty. | Tùy chỉnh Xboss |
| Công ty Đóng góp | Company Contribution | Tính toán đóng góp của công ty. | Tùy chỉnh Xboss |
| Tình trạng | State | Hiển thị trạng thái. | Tùy chỉnh Xboss |
| Khối tính toán | Computation Block | Chọn khối tính toán. | Tùy chỉnh Xboss |
| Số ngày trong tháng | Days in Month | Chọn số ngày trong tháng. | Tùy chỉnh Xboss |
| Tổng số ngày không hưởng lương | Total Unpaid Days | Tính tổng số ngày không hưởng lương. | Tùy chỉnh Xboss |
| Company | Company | Chọn công ty. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Lịch sử đóng góp từ lương | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Kiểu | Tự lấy | lấy từ Lịch sử đóng góp từ lương | - | Luôn sửa được |
| Mã | Tự lấy | lấy từ Kiểu | - | Luôn sửa được |
| Phiếu lương | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Từ ngày | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Đến ngày | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Tháng | Tự tính | tự tính từ Từ ngày (có lưu) | - | Luôn sửa được |
| Năm | Tự tính | tự tính từ Từ ngày (có lưu) | - | Luôn sửa được |
| Tháng/Năm | Tự tính | tự tính | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Phiếu lương | - | Luôn sửa được |
| Cơ sở đóng góp | Tự tính | tự tính từ Tiền tệ, Đến ngày (có lưu) | - | Luôn sửa được |
| Tỷ lệ đóng góp của Nhân viên (%) | Tự lấy | lấy từ Lịch sử đóng góp từ lương | - | Luôn sửa được |
| Đóng góp bởi Nhân viên | Tự tính | tự tính từ Đến ngày, Từ ngày, Cơ sở đóng góp, Tỷ lệ đóng góp của Nhân viên (%) (có lưu) | - | Luôn sửa được |
| Tỷ lệ đóng góp của Công ty (%) | Tự lấy | lấy từ Lịch sử đóng góp từ lương | - | Luôn sửa được |
| Công ty Đóng góp | Tự tính | tự tính từ Đến ngày, Từ ngày, Cơ sở đóng góp, Tỷ lệ đóng góp của Công ty (%) (có lưu) | - | Luôn sửa được |
| Tình trạng | Tự lấy | lấy từ Lịch sử đóng góp từ lương | - | Luôn sửa được |
| Khối tính toán | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số ngày trong tháng | Tự tính | mặc định Cố định 28 ngày; tự tính (có lưu) | - | Luôn sửa được |
| Tổng số ngày không hưởng lương | Tự tính | tự tính từ Từ ngày, Đến ngày, Phiếu lương (có lưu) | - | Luôn sửa được |
| Company | Tự lấy | lấy từ Phiếu lương | - | Không sửa tay (tự tính hoặc tự lấy) |

### Trường lựa chọn

Giá trị của Khối tính toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày | Tính toán dựa trên ngày |
| Tuần | Tính toán dựa trên tuần |
| Tháng | Tính toán dựa trị trên tuần |

Giá trị của Số ngày trong tháng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cố định 28 ngày | - |
| Linh hoạt | - |

## Giá trị tự động điền

Lúc tạo mới:
- Số ngày trong tháng: mặc định Cố định 28 ngày; tự tính (có lưu)

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Số ngày trong tháng, Tháng, Năm, Cơ sở đóng góp, Đóng góp bởi Nhân viên, Công ty Đóng góp, Khối tính toán, Tổng số ngày không hưởng lương

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Cơ sở đóng góp
Công thức: Cơ sở đóng góp = Giá trị tại Lịch sử đóng góp từ lương chuyển đổi sang Tiền tệ của Phiếu lương tại ngày Đến ngày.
Làm tròn: Chưa xác định [?].
Ngày: Tính đến ngày Đến ngày.
Tỷ giá: Lấy tỷ giá tại ngày Đến ngày.
Trường hợp biên: Nếu Phiếu lương không có Công ty, hệ thống lấy Công ty mặc định của hệ thống. Nếu Phiếu lương không có Tiền tệ, hệ thống lấy Tiền tệ của Công ty mặc định.

Số ngày trong tháng
Công thức: Số ngày trong tháng = Số ngày trong tháng tại Quy định đóng góp từ lương.
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Không có.

Tổng số ngày không hưởng lương
Công thức: Tổng số ngày không hưởng lương = Tổng số ngày không hưởng lương của Phiếu lương.
Làm tròn: Chưa xác định [?].
Ngày: Tính từ ngày Từ ngày đến ngày Đến ngày.
Tỷ giá: Không có.
Trường hợp biên: Nếu không có Phiếu lương, Tổng số ngày không hưởng lương bằng 0.

Tháng
Công thức: Tháng = Tháng của ngày Từ ngày.
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Không có.

Năm
Công thức: Năm = Năm của ngày Từ ngày.
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Không có.

Tháng/Năm
Công thức: Tháng/Năm = Tháng/Năm của ngày Từ ngày.
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Không có.

Công ty Đóng góp
Công thức: Không có.

Khối tính toán
Công thức: Khối tính toán = Khối tính toán tại Quy định đóng góp từ lương.
Làm tròn: Chưa xác định [?].
Ngày: Chưa xác định [?].
Tỷ giá: Không có.

Đóng góp bởi Nhân viên
Công thức: Không có.

Đóng góp của Công ty
Công thức: Không có.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Lịch sử đóng góp từ lương | Không sửa tay | Không |
| Từ ngày | Không sửa tay | Không |
| Đến ngày | Không sửa tay | Không |
| Company | Không sửa tay (tự tính hoặc tự lấy) | Không |

Các trường trong mục Dòng đóng góp phiếu lương không thể chỉnh sửa thủ công. Hệ thống tự động tính toán hoặc lấy dữ liệu cho trường Company.

Chưa xác định [?] điều kiện thêm hoặc xóa dòng đóng góp phiếu lương.
Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| user | có | - | - | - |
| Officer | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, chỉnh sửa và xóa các dòng đóng góp lương. Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu của công ty đang chọn hoặc không thuộc công ty nào. Hệ thống kiểm tra quyền truy cập dựa trên các nhóm quyền được gán cho người dùng. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Các chức năng và menu được ẩn hoặc hiện dựa trên nhóm quyền của người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Người dùng thuộc nhóm Nhân viên lương có quyền thực hiện các thao tác trên dòng đóng góp lương [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-066 | Trường Payslip không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/hr_payslip_contribution_line.md#trường) | Giữ nguyên vì trường này là trường bắt buộc và có liên kết với các trường khác. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payslip_contribution_line.md](../../_tech/nhan_su_luong/hr_payslip_contribution_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
