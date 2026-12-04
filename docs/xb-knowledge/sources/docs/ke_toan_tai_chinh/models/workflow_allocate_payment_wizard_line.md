---
title: Dòng hướng dẫn phân bổ thanh toán
linh_vuc: Kế toán & Tài chính
loai: wizard
model: workflow.allocate.payment.wizard.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Dòng hướng dẫn phân bổ thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Dòng hướng dẫn phân bổ thanh toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập thông tin vào Dòng hướng dẫn phân bổ thanh toán và thực hiện các thao tác nghiệp vụ liên quan
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng hướng dẫn phân bổ thanh toán: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Ngày thanh toán mặc định là gì?; Khi tạo mới hệ thống điền gì?
Hệ thống mặc định điền Ngày thanh toán lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Dòng hướng dẫn phân bổ thanh toán: Khi thay đổi Hình thức TT thì hệ thống làm gì?
Cách hỏi khác: Đổi Hình thức TT thì hiện ra cái gì?; Hệ thống điền gì khi đổi Hình thức TT?
Hệ thống điền Khế ước nhận nợ khi người dùng chọn hoặc đổi trường Hình thức TT.
Xem mục Giá trị tự động điền.

#### Dòng hướng dẫn phân bổ thanh toán: Khi đổi Hình thức TT thì trường nào thay đổi?
Cách hỏi khác: Đổi Hình thức TT thì hệ thống điền gì?
Hệ thống tự động điền Khế ước nhận nợ khi người dùng chọn hoặc đổi trường Hình thức TT.
Xem mục Giá trị tự động điền.

#### Dòng hướng dẫn phân bổ thanh toán: Ai có quyền xóa các dòng trong yêu cầu tạm ứng của nhân viên?
Cách hỏi khác: Người dùng thông thường có quyền xóa yêu cầu tạm ứng không?
Người dùng thuộc nhóm Người dùng thông thường có quyền Đọc, Ghi, Tạo và Xóa đối với các dòng trong yêu cầu tạm ứng của nhân viên.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng
Truy cập đường dẫn: không có.
Các danh mục cần khai báo trước:
*   Trình phân bổ nguồn vốn
*   Công ty
*   Tiền tệ
*   Phân bổ nguồn vốn
*   Hình thức TT
*   Nhà cung cấp
*   Ngoại tệ
*   Khế ước nhận nợ
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

### Dòng hướng dẫn phân bổ thanh toán
không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Nhập thông tin vào Dòng hướng dẫn phân bổ thanh toán.
2. Thực hiện các thao tác nghiệp vụ liên quan đến phân bổ thanh toán.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp không chứa thông tin về các nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể cho dòng hướng dẫn phân bổ thanh toán, các nội dung sau đây chưa xác định [?].

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Chọn chức năng chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].

Kết quả: Hệ thống tạo mới dòng hướng dẫn phân bổ thanh toán.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản phân bổ thanh toán đơn giản
Người dùng nhập thông tin vào Dòng hướng dẫn phân bổ thanh toán. Hệ thống thực hiện các thao tác nghiệp vụ liên quan đến phân bổ thanh toán. Chứng từ không có trường trạng thái. Hệ thống tự điền các trường chưa xác định [?]. Chứng từ được sinh ra sau khi thực hiện thao tác nghiệp vụ. Bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình của hệ thống.

Số liệu minh họa:
- Số tiền thanh toán: 1.000.000 VNĐ.
- Số tiền phân bổ: 1.000.000 VNĐ.
- Tài khoản Nợ: lấy từ trường cấu hình.
- Tài khoản Có: lấy từ trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (15 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trình phân bổ nguồn vốn | Allocate Payments Wizard | Chọn trình hướng dẫn phân bổ thanh toán. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Phân bổ nguồn vốn | Allocated Payment | Chọn dòng phân bổ thanh toán. | Tùy chỉnh Xboss |
| Ngày thanh toán | Payment Date | Chọn ngày thực hiện thanh toán. | Tùy chỉnh Xboss |
| Số tiền thanh toán | Payment Amount | Nhập số tiền thanh ý thanh toán. | Tùy chỉnh Xboss |
| Đối tượng | Partners | Chọn các đối tượng liên quan. | Tùy chỉnh Xboss |
| Hình thức TT | Payment Method | Chọn hình thức thanh toán. | Tùy chỉnh Xboss |
| Nội dung CK | Memo | Nhập nội dung chuyển khoản. | Tùy chỉnh Xboss |
| Ghi chú nội bộ | Internal Notes | Nhập ghi chú nội bộ. | Tùy chỉnh Xboss |
| Nhà cung cấp | Vendor | Nhập nhà cung cấp. | Tùy chỉnh Xboss |
| Số tiền phải trả (ngoại tệ) | Payment Amount (Foreign Currency) | Nhập số tiền phải trả bằng ngoại tệ. | Tùy chỉnh Xboss |
| Ngoại tệ | Foreign Currency | Chọn loại ngoại tệ. | Tùy chỉnh Xboss |
| Nhật ký vay | Is Loan Journal | Xác nhận nhật ký vay. | Tùy chỉnh Xboss |
| Khế ước nhận nợ | Promissory Note | Chọn khế ước nhận nợ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trình phân bổ nguồn vốn | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Trình phân bổ nguồn vốn | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Trình phân bổ nguồn vốn | - | Luôn sửa được |
| Phân bổ nguồn vốn | Người dùng nhập | - | - | Luôn sửa được |
| Ngày thanh toán | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Số tiền thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Đối tượng | Người dùng nhập | - | - | Luôn sửa được |
| Hình thức TT | Người dùng nhập | - | - | Luôn sửa được |
| Nội dung CK | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú nội bộ | Người dùng nhập | - | - | Luôn sửa được |
| Nhà cung cấp | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền phải trả (ngoại tệ) | Người dùng nhập | - | - | Luôn sửa được |
| Ngoại tệ | Tự lấy | lấy từ Hình thức TT | - | Luôn sửa được |
| Nhật ký vay | Tự lấy | lấy từ Hình thức TT | - | Luôn sửa được |
| Khế ước nhận nợ | Người dùng nhập | điền khi đổi Hình thức TT | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Ngày thanh toán: mặc định tính lúc tạo mới [Code]

Khi chọn hoặc đổi trường trên form:
- Khi đổi Hình thức TT: hệ thống điền Khế ước nhận nợ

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

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

Phân bổ thanh toán
Chưa xác định [?] hướng dẫn phân bổ thanh toán.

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
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường Công ty và quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Người dùng thuộc nhóm Người dùng thông thường có quyền Đọc, Ghi, Tạo và Xóa đối với các dòng trong yêu cầu tạm ứng của nhân viên [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-087 | Trường Phân bổ thanh toán không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/workflow_allocate_payment_wizard_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các bước xử lý nội bộ hoặc xử lý dữ liệu ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/workflow_allocate_payment_wizard_line.md](../../_tech/ke_toan_tai_chinh/workflow_allocate_payment_wizard_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
