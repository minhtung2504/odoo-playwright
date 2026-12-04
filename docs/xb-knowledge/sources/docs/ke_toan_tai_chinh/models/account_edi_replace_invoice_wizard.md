---
title: account.edi.replace.invoice.wizard
linh_vuc: Kế toán & Tài chính
loai: wizard
model: account.edi.replace.invoice.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# account.edi.replace.invoice.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ thay thế hóa đơn
- [Ai thao tác](#phân-quyền): Người dùng nội bộ và Quản trị viên
- [Quy trình](#quy-trình): Nhấn nút Create Replace Invoice để thực hiện quy trình thay thế hóa đơn
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Create Replace Invoice
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Liên kết với các bút toán mới được tạo từ hóa đơn gốc

## Hỏi đáp nhanh

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Hệ thống hiển thị gì sau khi tạo mới các bút toán?
Cách hỏi khác: Kết quả hiển thị sau khi thay thế hóa đơn là gì?; Sau khi bấm nút hệ thống hiện ra cái gì?
<đáp: Nếu chỉ có một bút toán mới được tạo, hệ thống hiển thị giao diện đơn lẻ của bút toán đó. Nếu có nhiều bút toán mới được tạo, hệ thống hiển thị danh sách các bút toán và lọc theo loại bút toán nếu tất cả các bút toán mới đều cùng loại. Xem mục Thay thế hóa đơn.*

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Hệ thống lấy dữ liệu từ đâu để tạo bút toán mới?
Cách hỏi khác: Dữ liệu tạo bút toán lấy từ đâu?; Nguồn dữ liệu của bút toán mới là gì?
<đáp: Hệ thống lấy dữ liệu từ hóa đơn gốc để tạo các bút toán mới. Các dòng chi tiết trong bút toán mới chỉ bao gồm các loại dòng sản phẩm, dòng phân đoạn và dòng ghi chú. Xem mục Thay thế hóa đơn.*

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Nội dung thông báo thay thế hóa đơn gồm những gì?
Cách hỏi khác: Thông báo thay thế hóa đơn hiển thị nội dung gì?; Hệ thống gửi thông báo gì khi thay thế?
<đáp: Nội dung thông báo bao gồm tên hóa đơn và lý do thay thế (nếu có). Xem mục Thay thế hóa đơn.*

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Hệ thống xử lý các dòng dữ liệu như thế nào khi thay thế hóa đơn?
Cách hỏi khác: Các dòng trong chứng từ gốc được xử lý ra sao?; Hệ thống lọc dòng sản phẩm như thế nào?
<đáp: Hệ thống lọc các dòng trong chứng từ gốc chỉ giữ lại các dòng thuộc loại Sản phẩm, Mục hoặc Ghi chú. Xem mục Create Replace Invoice.*

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Hệ thống chuyển hướng người dùng đến đâu sau khi thực hiện?
Cách hỏi khác: Sau khi bấm nút hệ thống đưa đến đâu?; Giao diện hiển thị sau khi thực hiện là gì?
<đáp: Hệ thống tự động chuyển hướng người dùng đến giao diện xem các bút toán mới được tạo. Xem mục Thay thế hóa đơn.*

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Chứng từ này có trường trạng thái không?
Cách hỏi khác: Có trạng thái cho chứng từ này không?; Kiểm tra trạng thái của chứng từ.
<đáp: Chứng từ này không có trường trạng thái. Xem mục Quy trình.*

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Ai có quyền thực hiện thao tác trên mẫu dữ liệu Thay thế hóa đơn?
Cách hỏi khác: Ai được phép thực hiện thay thế hóa đơn?; Quyền hạn của người dùng nội bộ là gì?
<đáp: Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu Thay thế hóa đơn. Xem mục Phân quyền.*

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Khi nhấn nút thay thế hóa đơn, hệ thống thực hiện những hành động gì?
Cách hỏi khác: Nhấn nút thay thế hóa đơn thì hệ thống làm gì?; quy trình thay thế hóa đơn gồm những gì?
Hệ thống tạo mới các Bút toán dựa trên dữ liệu của hóa đơn gốc. Hệ thống gửi thông báo nội bộ cho các bút toán mới với nội dung thay thế hóa đơn. Hệ thống tự động chuyển hướng người dùng đến giao diện xem các bút toán mới được tạo. Xem mục Liên kết phân hệ khác.

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Ai có quyền thực hiện thao tác trên mẫu dữ liệu Thay thế hóa đơn?
Cách hỏi khác: Ai được quyền thay thế hóa đơn?; quyền thực hiện thay thế hóa đơn?
Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu Thay thế hóa đơn. Quản trị viên có quyền thực hiện mọi thao tác trên hệ thống. Xem mục Phân quyền.

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Hệ thống lọc những dòng nào từ chứng từ gốc khi thực hiện thay thế?
Cách hỏi khác: Các dòng nào được giữ lại khi thay thế?; lọc dòng nào từ chứng từ gốc?
Hệ thống lọc các dòng trong chứng từ gốc chỉ giữ lại các dòng thuộc loại Sản phẩm, Mục hoặc Ghi chú. Xem mục Nút bấm và chức năng.

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Hệ thống hiển thị như thế nào nếu có nhiều bút toán mới được tạo?
Cách hỏi khác: Hiển thị thế nào khi có nhiều bút toán mới?; nếu có nhiều bút toán mới thì hiển thị gì?
Hệ thống hiển thị danh sách các bút toán và lọc theo loại bút toán nếu tất cả các bút toán mới đều cùng loại. Xem mục Liên kết phân hệ khác.

#### account.edi.replace.invoice.wizard: Thay thế hóa đơn: Các bước xử lý của nút Create Replace Invoice là gì?
Cách hỏi khác: Quy trình của nút Create Replace Invoice?; nút Create Replace Invoice làm gì?
Hệ thống lấy dữ liệu từ chứng từ gốc và áp dụng các thay đổi từ trường Ngày, Ghi chú và Sổ nhật ký. Hệ thống lọc các dòng trong chứng từ gốc chỉ giữ lại các dòng thuộc loại Sản phẩm, Mục hoặc Ghi chú. Hệ thống tạo các chứng từ mới dựa trên dữ liệu đã xử lý. Hệ thống gửi thông báo vào nhật ký hoạt động của chứng từ mới với nội dung thay thế dựa trên tên chứng từ gốc và lý do thay thế. Hệ thống điều hướng người dùng đến giao diện xem các chứng từ mới được tạo. Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình xử lý
Nhấn nút Create Replace Invoice để thực hiện quy trình.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Create Replace Invoice** | - | - |

> **Lưu ý:** Các bước xử lý sau khi nhấn nút chưa xác định [?].

## Hướng dẫn thao tác

1. Nhấn nút Create Replace Invoice.
2. Hệ thống thực hiện xử lý thay thế hóa đơn.

Kết quả: Hệ thống thực hiện thay thế hóa đơn.

## Kịch bản minh họa

Người dùng thực hiện quy trình thay thế hóa đơn từ một hóa đơn gốc đã tồn tại.

Các bước thực hiện:
1. Người dùng nhấn nút Create Replace Invoice trên chứng từ.
2. Hệ thống lấy dữ liệu từ chứng từ gốc và áp dụng các thay đổi từ trường Ngày, Ghi chú và Sổ nhật ký.
3. Hệ thống lọc các dòng trong chứng từ gốc và chỉ giữ lại các dòng thuộc loại Sản phẩm, Mục hoặc Ghi chú.
4. Hệ thống tạo các chứng từ mới dựa trên dữ liệu đã xử lý.
5. Hệ thống gửi thông báo vào nhật ký hoạt động của chứng từ mới với nội dung thay thế dựa trên tên chứng từ gốc và lý do thay thế.
6. Hệ thống điều hướng người dùng đến giao diện xem các chứng từ mới được tạo.

Số liệu minh họa:
- Hóa đơn gốc có các dòng sản phẩm và dòng ghi chú.
- Người dùng thay đổi nội dung tại trường Ghi chú và chọn Sổ nhật ký mới.
- Sau khi nhấn nút, hệ thống tạo mới các bút toán dựa trên dữ liệu hiện tại của hóa đơn gốc.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Kết quả:
- Hệ thống sinh chứng từ ở trạng thái chưa xác định [?].
- Hệ thống gửi thông báo nội bộ cho các bút toán mới với nội dung thay thế hóa đơn.
- Nội dung thông báo bao gồm tên hóa đơn và lý do thay thế (nếu có).
- Nếu chỉ có một bút toán mới được tạo, hệ thống hiển thị giao diện đơn lẻ của bút toán đó.
- Nếu có nhiều bút toán mới được tạo, hệ thống hiển thị danh sách các bút toán và lọc theo loại bút toán nếu tất cả các bút toán mới đều cùng loại.

> **Lưu ý:** Các bước xử lý sau khi nhấn nút chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Sổ nhật ký | Journal | Chọn sổ nhật ký để ghi nhận bút toán. | Tùy chỉnh Xboss |
| Hóa đơn bán ra (hóa đơn đầu ra) | Customer Invoice | Chọn hóa đơn bán ra để liên kết. | Tùy chỉnh Xboss |
| Date | Date | Chọn ngày thực hiện giao dịch. | Tùy chỉnh Xboss |
| Reason Create Replace Invoice | Reason Create Replace Invoice | Ghi lý do thay thế hóa đơn. | Tùy chỉnh Xboss |
| S-invoice Replace Note | S-invoice Replace Note | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Sổ nhật ký | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Hóa đơn bán ra (hóa đơn đầu ra) | Người dùng nhập | - | - | Luôn sửa được |
| Date | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Reason Create Replace Invoice | Người dùng nhập | - | - | Luôn sửa được |
| S-invoice Replace Note | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create Replace Invoice | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Create Replace Invoice
- Kích hoạt: nút Create Replace Invoice trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy dữ liệu từ chứng từ gốc và áp dụng các thay đổi từ trường Ngày, Ghi chú và Sổ nhật ký.
  2. Hệ thống lọc các dòng trong chứng từ gốc chỉ giữ lại các dòng thuộc loại Sản phẩm, Mục hoặc Ghi chú.
  3. Hệ thống tạo các chứng từ mới dựa trên dữ liệu đã xử lý.
  4. Hệ thống gửi thông báo vào nhật ký hoạt động của chứng từ mới với nội dung thay thế dựa trên tên chứng từ gốc và lý do thay thế.
  5. Hệ thống điều hướng người dùng đến giao diện xem các chứng từ mới được tạo.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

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

Chi tiết điều kiện thay đổi

- Cho phép thêm hoặc xóa các trường khi trạng thái là chưa xác định [?].
- Cho phép xóa chứng từ khi trạng thái là chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động cho nghiệp vụ này.

## Liên kết phân hệ khác

Khi thực hiện xác nhận trên chứng từ Thay thế hóa đơn, hệ thống thực hiện các hành động sau:

### Thay thế hóa đơn
Khi người dùng nhấn nút Xác nhận, hệ thống thực hiện tạo mới các Bút toán dựa trên dữ liệu của hóa đơn gốc.

Cơ chế hoạt động:
1. Hệ thống lấy dữ liệu từ hóa đơn gốc để tạo các bút toán mới.
2. Các dòng chi tiết trong bút toán mới chỉ bao gồm các loại dòng sản phẩm, dòng phân đoạn và dòng ghi chú.
3. Hệ thống gửi thông báo nội bộ cho các bút toán mới với nội dung thay thế hóa đơn. Nội dung thông báo bao gồm tên hóa đơn và lý do thay thế (nếu có).
4. Hệ thống tự động chuyển hướng người dùng đến giao diện xem các bút toán mới được tạo.

Kết quả hiển thị:
- Nếu chỉ có một bút toán mới được tạo, hệ thống hiển thị giao diện đơn lẻ của bút toán đó.
- Nếu có nhiều bút toán mới được tạo, hệ thống hiển thị danh sách các bút toán và lọc theo loại bút toán nếu tất cả các bút toán mới đều cùng loại.

> **Lưu ý:** Hệ thống thực hiện tạo mới bút toán dựa trên dữ liệu hiện tại của hóa đơn gốc tại thời điểm xác nhận.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu Thay thế hóa đơn.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên các nhóm người dùng được gán cho tài khoản. Đối với dữ liệu đa công ty, mẫu dữ liệu này không có trường Công ty và chưa có quy tắc lọc theo công ty [?].

Các nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?]. Vai trò của người dùng được quy định như sau:
- Người dùng nội bộ: Có quyền thực hiện các thao tác trên mẫu dữ liệu Thay thế hóa đơn.
- Quản trị viên: Có quyền thực hiện mọi thao tác trên hệ thống.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_edi_replace_invoice_wizard.md](../../_tech/ke_toan_tai_chinh/account_edi_replace_invoice_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
