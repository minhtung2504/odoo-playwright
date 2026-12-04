---
title: Cơ sở thay đổi hành động đóng góp từ lương
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.payroll.contrib.action.change.base
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Cơ sở thay đổi hành động đóng góp từ lương

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Cơ sở thay đổi hành động đóng góp từ lương: Khi chọn hoặc đổi trường Đăng ký Đóng góp từ Lương thì hệ thống làm gì?
Cách hỏi khác: -
Hệ thống tự động điền Cơ sở tính toán. Xem mục Giá trị tự động điền.

#### Làm thế nào để tạo mới cơ sở thay đổi hành động đóng góp từ Lương?
Cách hỏi khác: -
Nhập thông tin vào các trường bắt buộc gồm Đăng ký Đóng góp từ Lương và Cơ sở tính toán. Nhấn nút để lưu và tạo mới chứng từ. Xem mục Hướng dẫn thao tác.

#### Cơ sở thay đổi hành động đóng góp từ lương: Các bản ghi Đóng góp từ Lương có được phép khác loại tiền tệ không?
Cách hỏi khác: -
Không được phép. Hệ thống yêu cầu tất cả các bản ghi Đóng góp từ Lương được chọn phải có cùng loại tiền tệ. Xem mục Sửa và xóa theo trạng thái.

#### Cơ sở thay đổi hành động đóng góp từ lương: Các trường nào là bắt buộc khi tạo mới?
Cách hỏi khác: -
Đăng ký Đóng góp từ Lương và Cơ sở tính toán là các trường bắt buộc. Xem mục Hướng dẫn thao tác.

#### Cơ sở thay đổi hành động đóng góp từ lương: Hệ thống tự động điền thông tin gì khi thay đổi Đăng ký Đóng góp từ Lương?
Cách hỏi khác: -
Hệ thống tự động điền Cơ sở tính toán. Xem mục Giá trị tự động điền.

#### Cơ sở thay đổi hành động đóng góp từ lương: Ai có quyền thực hiện các thao tác trên hành động thay đổi cơ sở lương?
Cách hỏi khác: Ai được phép sửa cơ sở lương?; Quy định phân quyền cho hành động thay đổi cơ sở lương?
Người dùng thuộc nhóm Nhân viên lương có quyền xem, tạo, sửa và xóa các bản ghi liên quan đến hành động thay đổi cơ sở lương.
Xem mục Phân quyền.

#### Cơ sở thay đổi hành động đóng góp từ lương: Hệ thống có quy định gì về loại tiền tệ khi thực hiện các thao tác Đóng góp từ Lương?
Cách hỏi khác: Lưu ý về tiền tệ khi đóng góp từ lương?; Quy định loại tiền tệ?
Hệ thống yêu cầu tất cả các bản ghi Đóng góp từ Lương được chọn phải có cùng loại tiền tệ.
Xem mục Sửa và xóa theo trạng thái.

#### Cơ sở thay đổi hành động đóng góp từ lương: Hệ thống báo lỗi gì khi lưu thay đổi Đăng ký Đóng góp từ Lương?
Cách hỏi khác: Lỗi khi lưu Đăng ký Đóng góp từ Lương?; Thông báo lỗi tiền tệ?
Hệ thống báo lỗi "All the selected Payroll Contribution Registers must have the same currency".
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước: Tiền tệ.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới cơ sở thay đổi hành động đóng góp từ lương.
2. Cập nhật thông tin chi tiết cho cơ sở thay đổi hành động đóng góp từ lương.
3. Xác nhận và lưu thông tin cơ sở thay đổi hành động đóng góp từ lương.

## Hướng dẫn thao tác

1. Truy cập menu [?] để tìm chức năng tạo mới.
2. Nhập thông tin vào các trường bắt buộc:
   - Đăng ký Đóng góp từ Lương
   - Cơ sở tính toán
3. Nhấn nút [?] để lưu và tạo mới chứng từ.

Kết quả: Hệ thống tạo mới chứng từ Cơ sở thay đổi hành động đóng góp từ Lương với các thông tin đã nhập.

## Kịch bản minh họa

Người dùng tạo mới cơ sở thay đổi hành động đóng góp từ lương với các thông tin cơ bản. Hệ thống tự điền các trường dựa trên cấu hình mặc định của hệ thống. Người dùng cập nhật thông tin chi tiết cho cơ sở thay đổi hành động đóng góp từ lương. Sau khi xác nhận và lưu thông tin, hệ thống ghi nhận dữ liệu.

Số liệu minh họa:
- Số tiền đóng góp: 1.000.000
- Số tiền lương: 10.000.000

Chứng từ được sinh:
Cơ sở thay đổi hành động đóng góp từ lương.

Bút toán:
Nợ: Tài khoản lấy từ trường cấu hình
Có: Tài khoản lấy từ trường cấu hình

Chưa xác định [?] các bước xử lý sau khi lưu và các bút toán cụ thể do thiếu dữ kiện.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đăng ký Đóng góp từ Lương | Payroll Contribution Register | Dùng để đăng ký các loại đóng góp từ lương. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Dùng để chọn loại tiền tệ cho giao dịch. | Tùy chỉnh Xboss |
| Cơ sở tính toán cuối cùng | Last Computation Base | Lưu trữ giá trị cơ sở tính toán gần nhất. | Tùy chỉnh Xboss |
| Cơ sở tính toán | Computation Base | Dùng làm cơ sở để tính toán các khoản đóng góp. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đăng ký Đóng góp từ Lương | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Đăng ký Đóng góp từ Lương | - | Luôn sửa được |
| Cơ sở tính toán cuối cùng | Tự tính | tự tính từ Đăng ký Đóng góp từ Lương | - | Luôn sửa được |
| Cơ sở tính toán | Người dùng nhập | điền khi đổi Đăng ký Đóng góp từ Lương | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đăng ký Đóng góp từ Lương: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Đăng ký Đóng góp từ Lương: hệ thống điền Cơ sở tính toán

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
| Lưu thay đổi Đăng ký Đóng góp từ Lương | "All the selected Payroll Contribution Registers must have the same currency" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

> **Lưu ý:** Khi thực hiện các thao tác liên quan đến Đóng góp từ lương, hệ thống yêu cầu tất cả các bản ghi Đóng góp từ lương được chọn phải có cùng loại tiền tệ.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhân viên lương được quyền xem, tạo, sửa và xóa các bản ghi liên quan đến hành động thay đổi cơ sở lương.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với dữ liệu đa công ty, mẫu dữ liệu này không có trường công ty và chưa có quy tắc lọc theo công ty [?]. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

Vai trò Nhân viên lương có quyền thực hiện các thao tác trên hành động thay đổi cơ sở lương. Các quyền khác chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_payroll_contrib_action_change_base.md](../../_tech/nhan_su_luong/hr_payroll_contrib_action_change_base.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
