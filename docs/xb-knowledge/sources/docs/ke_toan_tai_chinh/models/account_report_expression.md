---
title: Chi tiết báo cáo kế toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.report.expression
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chi tiết báo cáo kế toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chi tiết báo cáo kế toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem chi tiết báo cáo kế toán và thực hiện các thao tác nghiệp vụ liên quan.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tạo hoặc ghi dữ liệu vào Thẻ tài khoản khi tạo mới hoặc cập nhật thông tin.

## Hỏi đáp nhanh

#### Chi tiết báo cáo kế toán: Hệ thống làm gì khi lưu thay đổi Công thức?
Cách hỏi khác: Lưu công thức thì sao?; Lưu thay đổi Công thức
Hệ thống báo lỗi "Invalid domain for expression '%s' of line '%s': %s".
Xem mục Quy tắc chặn.

#### Chi tiết báo cáo kế toán: Tại sao hệ thống báo lỗi khi lưu thay đổi Kết chuyển sang hoặc Nhãn?
Cách hỏi khác: Lỗi khi lưu Kết chuyển sang; Lỗi khi lưu Nhãn
Hệ thống báo lỗi "You cannot use the field carryover_target in an expression that does not have the label starting with _carryover_" hoặc "When targeting an expression for carryover, the label of that expression must start with _applied_carryover_".
Xem mục Quy tắc chặn.

#### Chi tiết báo cáo kế toán: Hệ thống báo lỗi gì khi lưu thay đổi Công cụ tính toán hoặc Dòng báo cáo?
Cách hỏi khác: Lỗi khi lưu Công cụ tính toán; Lỗi khi lưu Dòng báo cáo
Hệ thống báo lỗi "Groupby feature isn't supported by '%(engine)s' engine. Please remove the groupby value on '%(report_line)s'".
Xem mục Quy tắc chặn.

#### Chi tiết báo cáo kế toán: Hệ thống tự động điền những gì khi tạo mới chứng từ?
Cách hỏi khác: Các trường tự động điền; Tạo mới tự điền gì?
Hệ thống mặc định Đến ngày vào những ngày nhất định, Tăng trưởng tốt khi dương là True và Có sử dụng đối soát là False.
Xem mục Giá trị tự động điền.

#### Chi tiết báo cáo kế toán: Khi cập nhật thông tin chứng từ, hệ thống thực hiện hành động gì?
Cách hỏi khác: Cập nhật chứng từ thì sao?; Cập nhật thông tin chứng từ
Hệ thống thực hiện tạo mới hoặc cập nhật dữ liệu vào Thẻ tài khoản.
Xem mục Liên kết phân hệ khác.

#### Chi tiết báo cáo kế toán: Khi cập nhật chứng từ hệ thống có ghi dữ liệu vào đâu không?
Cách hỏi khác: Cập nhật chứng từ có liên quan đến thẻ tài khoản không?; Cập nhật chứng từ ghi vào đâu?
Hệ thống thực hiện tạo mới hoặc cập nhật dữ liệu vào Thẻ tài khoản khi người dùng thực hiện thao tác tạo mới hoặc chỉnh sửa trên chứng từ. Xem mục Liên kết phân hệ khác.

#### Chi tiết báo cáo kế toán: Ai có quyền chỉnh sửa các biểu thức báo cáo kế toán?
Cách hỏi khác: Ai được quyền sửa biểu thức báo cáo?; Quyền chỉnh sửa biểu thức báo cáo?
Nhóm Người dùng kế toán có quyền xem và chỉnh sửa các biểu thức báo cáo kế toán. Xem mục Phân quyền.

#### Chi tiết báo cáo kế toán: Hệ thống có cho phép xóa chứng từ không?
Cách hỏi khác: Có xóa được chứng từ không?; Xóa chứng từ như thế nào?
Người dùng có thể xóa chứng từ khi chứng từ ở trạng thái chưa xác định [?]. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết báo cáo kế toán: Hệ thống có ghi dữ liệu sang phân hệ nào khi cập nhật?
Cách hỏi khác: Cập nhật có ghi sang thẻ tài khoản không?; Liên kết với phân hệ nào?
Hệ thống thực hiện tạo mới hoặc cập nhật dữ liệu vào Thẻ tài khoản khi thực hiện các thao tác liên quan đến việc tạo mới hoặc cập nhật thông tin. Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Đường dẫn menu: không có
Danh mục cần khai báo trước: không có
Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Xem chi tiết báo cáo kế toán.
2. Thực hiện các thao tác nghiệp vụ liên quan đến báo cáo kế toán.

## Hướng dẫn thao tác

1. Chọn mục tương ứng trong hệ thống.
2. Nhập các thông tin bắt buộc:
   - Nhãn
   - Công cụ tính toán
   - Công thức
   - Đến ngày
3. Nhấn nút để lưu thông tin.

Kết quả: Hệ thống ghi nhận thông tin chi tiết báo cáo kế toán mới.

## Kịch bản minh họa

Người dùng xem chi tiết báo cáo kế toán và thực hiện cập nhật thông tin. Khi người dùng thực hiện thao tác chỉnh sửa trên chứng từ, hệ thống thực hiện cập nhật dữ liệu vào Thẻ tài khoản.

Hiện tại chưa xác định [?] các bút toán Nợ/Có hoặc các phiếu kho, dự án, lương liên quan đến chức năng này.

### Kịch bản 2: Tạo mới báo cáo kế toán

Người dùng xem chi tiết báo cáo kế toán và thực hiện tạo mới. Khi người dùng thực hiện thao tác tạo mới trên chứng từ, hệ thống thực hiện tạo mới dữ liệu vào Thẻ tài khoản.

Hiện tại chưa xác định [?] các bút toán Nợ/Có hoặc các phiếu kho, dự án, lương liên quan đến chức năng này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 4 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhãn | Label | Hiển thị tên gọi của trường. | Chuẩn Odoo |
| Công cụ tính toán | Computation Engine | Chọn công cụ để tính toán giá trị. | Chuẩn Odoo |
| Công thức | Formula | Nhập công thức tính toán chính. | Chuẩn Odoo |
| Công thức phụ | Subformula | Nhập công thức phụ bổ trợ. | Chuẩn Odoo |
| Đến ngày | Date Scope | Chọn phạm vi thời gian tính toán. | Chuẩn bị ghi đè |
| Loại số liệu | Figure Type | Chọn loại số liệu hiển thị. | Chuẩn Odoo |
| Tăng trưởng tốt khi dương | Is Growth Good when Positive | Đánh dấu tăng trưởng tốt khi giá trị dương. | Chuẩn Odoo |
| Để trống nếu là 0 | Blank if Zero | Ẩn giá trị 0 khi hiển thị. | Chuẩn Odoo |
| Sử dụng số tiền còn lại | Use Amount Residual | Lấy số tiền còn lại thay vì số dư. | Tùy chỉnh Xboss |
| Có sử dụng đối soát | Use Reconcile | Lấy số tiền đối soát thay vì số dư. | Tùy chỉnh Xboss |
| Điều kiện lọc đối soát | Reconcile Domain | Thiết lập điều kiện lọc đối soát. | Tùy chỉnh Xboss |
| Diễn giải | Description | Diễn giải ý nghĩa của công thức. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhãn | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công cụ tính toán | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công thức | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công thức phụ | Người dùng nhập | - | - | Luôn sửa được |
| Đến ngày | Người dùng nhập | mặc định Đúng vào những ngày nhất định | Luôn bắt buộc | Luôn sửa được |
| Loại số liệu | Người dùng nhập | - | - | Luôn sửa được |
| Tăng trưởng tốt khi dương | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Để trống nếu là 0 | Người dùng nhập | - | - | Luôn sửa được |
| Sử dụng số tiền còn lại | Người dùng nhập | - | - | Luôn sửa được |
| Có sử dụng đối soát | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Điều kiện lọc đối soát | Người dùng nhập | - | - | Luôn sửa được |
| Diễn giải | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Công cụ tính toán:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Miền Odoo | Tính toán dựa trên phạm vi miền dữ liệu Odoo |
| Thẻ thuế | Tính toán dựa trên các thẻ thuế |
| Tổng hợp các công thức khác | Tính toán dựa niệm sử dụng các công thức khác |
| Tiền tố của mã tài khoản | Tính toán dựa trên tiền tố của mã tài khoản |
| Giá trị ngoài | Tính toán dựa trên giá trị bên ngoài |
| Hàm python tùy chỉnh | Tính toán dựa trên hàm Python tùy chỉnh |

Giá trị của Đến ngày:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Từ đầu | - |
| Từ đầu năm tài chính | - |
| Vào đầu năm tài chính | - |
| Vào đầu kỳ | - |
| Dựa vào từng loại của tài khoản | - |
| Đúng vào những ngày nhất định | - |
| Từ kỳ tính thuế trước | - |
| Quý này năm nay | - |
| Quý này năm trước | - |
| Qúy này năm nay | - |
| Quý này năm trước | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đến ngày: mặc định Đúng vào những ngày nhất định
- Tăng trưởng tốt khi dương: mặc định True
- Có sử dụng đối soát: mặc định False

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Có thể kiểm toán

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
| Lưu thay đổi Công thức | "Invalid domain for expression '%s' of line '%s': %s" | [?] |
| Lưu thay đổi Kết chuyển sang, Nhãn | "You cannot use the field carryover_target in an expression that does not have the label starting with _carryover_" | [?] |
| Lưu thay đổi Kết chuyển sang, Nhãn | "When targeting an expression for carryover, the label of that expression must start with _applied_carryover_" | [?] |
| Lưu thay đổi Công cụ tính toán, Dòng báo cáo | "Groupby feature isn't supported by '%(engine)s' engine. Please remove the groupby value on '%(report_line)s'" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Expressions using 'domain' engine should all have a subformula." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The expression label must be unique per report line." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

Thêm và xóa
Người dùng có thể thêm hoặc xóa dữ liệu khi chứng từ ở trạng thái chưa xác định [?].

Xóa chứng từ
Người dùng có thể xóa chứng từ khi chứng từ ở trạng thái chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Hệ thống thực hiện tạo hoặc ghi dữ liệu vào Thẻ tài khoản khi thực hiện các thao tác liên quan đến việc tạo mới hoặc cập nhật thông tin.

Chi tiết báo cáo kế toán
Khi tạo hoặc cập nhật chứng từ, hệ thống thực hiện các hành động sau:
- Tạo mới hoặc cập nhật dữ liệu vào Thẻ tài khoản.

> **Lưu ý:** Các hành động này diễn ra khi người dùng thực hiện thao tác tạo mới hoặc chỉnh sửa trên chứng từ.

Hiện tại chưa xác định [?] các bút toán Nợ/Có hoặc các phiếu kho, dự án, lương liên quan đến chức năng này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các quy tắc.

Nhóm Người dùng kế toán có quyền xem và chỉnh sửa các biểu thức báo cáo kế toán. Nhóm Quản trị viên kế toán có quyền đầy đủ bao gồm tạo mới, chỉnh sửa và xóa. Các chức năng và menu sẽ bị ẩn nếu nhóm người dùng không có quyền truy cập. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền như xóa các thẻ đã lưu trữ.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò khác và các quy tắc lọc bản ghi chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-053 | Hệ thống có chứa các dòng chú thích mã nguồn với nội dung TODO hoặc FIXME và lệnh in dữ liệu. | Việc tồn tại các dòng chú thích này không ảnh hưởng đến tính năng nghiệp vụ của báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_expression.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là ghi chú của lập trình viên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_report_expression.md](../../_tech/ke_toan_tai_chinh/account_report_expression.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
