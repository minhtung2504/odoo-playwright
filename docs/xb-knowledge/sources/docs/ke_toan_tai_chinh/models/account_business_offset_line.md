---
title: Dòng bù trừ công nợ
linh_vuc: Kế toán – Bù trừ công nợ
loai: chung_tu
model: account.business.offset.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Dòng bù trừ công nợ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng cho phép tạo và quản lý các dòng bù trừ công nợ.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới dòng bù trừ công nợ và xác nhận thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi ngoài trạng thái Dự thảo hoặc khi số tiền phân bổ âm.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng bù trừ công nợ: Hệ thống báo lỗi gì khi nhập số tiền phân bổ là số âm?
Cách hỏi khác: Lỗi khi nhập số âm; Tại sao không lưu được số âm?
Hệ thống hiển thị thông báo "Allocated amount cannot be negative." khi số tiền phân bổ là số âm. Xem mục Sửa và xóa theo trạng thái.

#### Dòng bù trừ công nợ: Có thể xóa dòng bù trừ công nợ khi ở trạng thái Dự thảo không?
Cách hỏi khác: Xóa khi đang là Dự thảo; Cho phép xóa khi ở trạng thái Dự thảo không?
Chưa xác định [?].
Xem mục Các trường.

#### Dòng bù trừ công nợ: Nhấn nút Lưu khi đang ở trạng thái Đã thanh toán sẽ xảy ra điều gì?
Cách hỏi khác: Lưu khi đã thanh toán; Có sửa được khi đã thanh toán không?
Hệ thống không cho phép sửa khi dòng bù trừ công nợ ở trạng thái Đã thanh toán. Xem mục Sửa và xóa theo trạng thái.

#### Dòng bù trừ công nợ: Làm thế nào để tạo mới một dòng bù trừ công nợ?
Cách hỏi khác: Cách tạo mới; Các bước tạo mới dòng bù trừ công nợ?
Người dùng truy cập menu Dòng bù trừ công nợ, nhấn nút Tạo, nhập thông tin vào các trường bắt buộc và nhấn nút Lưu. Xem mục Tạo mới.

#### Xóa dòng bù trừ công nợ
Cách hỏi khác: Xóa dòng bù trừ công nợ như thế nào
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng bù trừ công nợ: Quyền hạn thực hiện bù trừ công nợ
Cách hỏi khác: Ai được quyền làm bù trừ công nợ; Người dùng nào được quyền tạo dòng bù trừ
Người dùng thuộc nhóm Người dùng bù trừ kinh doanh và Quản trị viên bù trừ kinh doanh có quyền Đọc, Ghi, Tạo và Xóa bản ghi. Quy tắc lọc bản ghi chưa được thiết lập [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở chứng từ tại đường dẫn: không có.
Danh mục cần khai báo trước:
- Bù trừ công nợ
- Định khoản
- Chứng từ
- Đối tượng
- Tiền tệ
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới dòng bù trừ công nợ.
2. Lưu và xác nhận thông tin.
3. Thực hiện bù trừ công nợ.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Dòng bù trừ công nợ.
2. Nhấn nút Tạo.
3. Nhập thông tin vào các trường bắt buộc.
4. Nhấn nút Lưu.

Kết quả: Hệ thống tạo mới dòng bù trừ công nợ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản bù trừ công nợ đơn giản
1. Tạo mới dòng bù trừ công nợ.
2. Lưu và xác nhận thông tin.
3. Thực hiện bù trừ công nợ.
Hệ thống tự điền các trường chưa xác định [?].
Chứng từ được sinh là dòng bù trừ công nợ.
Bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình, không có dữ kiện về tài khoản cụ thể.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Bù trừ công nợ | Business Offset | Chọn chứng từ bù trừ công nợ. | Tùy chỉnh Xboss |
| Bên | Side | Chọn bên Nợ hoặc Có của dòng bút toán. | Tùy chỉnh Xboss |
| Định khoản | Journal Item | Chọn dòng bút toán liên quan. | Tùy chỉnh Xboss |
| Chứng từ | Document | Chọn chứng từ kế toán. | Tùy chỉnh Xboss |
| Số chứng từ | Number | Số hiệu của chứng từ. | Tùy chỉnh Xboss |
| Ngày | Date | Ngày lập chứng từ. | Tùy chỉnh Xboss |
| Ngày đến hạn | Date Maturity | Ngày đến hạn thanh toán. | Tùy chỉnh Xboss |
| Đối tượng | Partner | Chọn đối tượng kinh doanh. | Tùy chỉnh Xboss |
| Còn lại | Residual | Số tiền còn lại sau khi thanh toán. | Tùy chỉnh Xboss |
| Cần đối chiếu | To Reconcile | Số tiền cần đối chiếu. | Tùy chỉnh Xboss |
| Tiền tệ | Company Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Bù trừ công nợ | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Bên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Định khoản | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Chứng từ | Tự lấy | lấy từ Định khoản | - | Luôn sửa được |
| Số chứng từ | Tự lấy | lấy từ Định khoản | - | Luôn sửa được |
| Ngày | Tự lấy | lấy từ Định khoản | - | Luôn sửa được |
| Ngày đến hạn | Tự lấy | lấy từ Định khoản | - | Luôn sửa được |
| Đối tượng | Tự lấy | lấy từ Định khoản | - | Luôn sửa được |
| Còn lại | Tự lấy | lấy từ Định khoản | - | Luôn sửa được |
| Cần đối chiếu | Người dùng nhập | điền khi đổi Cần đối chiếu | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Bù trừ công nợ | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Bên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nợ | Ghi nhận nợ phải thu |
| Có | Ghi nhận nợ phải trả |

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

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Bù trừ công nợ, Cần đối chiếu | "Reconciliation lines can only be modified in Draft state." | [?] |
| Lưu thay đổi Bù trừ công nợ, Cần đối chiếu | "Allocated amount cannot be negative." | [?] |
| Lưu | "Reconciliation lines can only be removed in Draft state." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Dòng bù trừ công nợ | Dự thảo | Cho phép sửa |
| Dòng bù trừ công nợ | Đã xác nhận | Không cho phép sửa |
| Dòng bù trừ công nợ | Đã thanh toán | Không cho phép sửa |
| Dòng bù trừ công nợ | Đã hủy | Không cho phép sửa |

Chi tiết điều kiện:
*   Thêm/Sửa: Hệ thống chỉ cho phép chỉnh sửa các dòng bù trừ công nợ khi ở trạng thái Dự thảo.
*   Xóa: Chưa xác định [?].

> **Lưu ý:** Hệ thống hiển thị thông báo "Reconciliation lines can only be modified in Draft state." khi cố gắng chỉnh sửa ngoài trạng thái Dự thảo. Hệ thống hiển thị thông báo "Allocated amount cannot be negative." khi số tiền phân bổ là số âm.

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
| account business offset user | có | có | có | có |
| account business offset admin | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp qua nhóm người dùng; người dùng thuộc nhóm Người dùng bù trừ kinh doanh và Quản trị viên bù trừ kinh doanh đều có quyền Đọc, Ghi, Tạo và Xóa bản ghi. Quy tắc lọc bản ghi chưa được thiết lập [?]. Vì mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty, dữ liệu hiển thị không bị giới hạn theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống [?]. Vai trò cụ thể của từng nhóm chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-119 | Trường Business Offset không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm hoặc các báo cáo. |
| HT-KT-120 | Trường Side không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md#trường) | Giúc nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc tính toán trên hệ thống. |
| HT-KT-121 | Trường Journal Item không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md#trường) | Giữ nguyên vì trường này được sử dụng làm nguồn cho các trường liên quan và ràng buộc dữ liệu. |
| HT-KT-122 | Trường Chứng từ không xuất hiện trên giao diện người dùng. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính toán và quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md#trường) | Giữ nguyên vì trường này được sử dụng cho mục đích nội bộ hoặc logic xử lý ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_business_offset_line.md](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
