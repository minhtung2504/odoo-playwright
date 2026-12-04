---
title: re.loan.link.payment.wizard
linh_vuc: Kế toán & Tài chính
loai: wizard
model: re.loan.link.payment.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# re.loan.link.payment.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng chọn các khoản thanh toán cần liên kết rồi nhấn nút Link để hệ thống cập nhật trường Thanh toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Link kiểm tra các điều kiện liên kết thanh toán và gán thanh toán cho dòng báo cho.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi chọn dòng báo cho và thanh toán chưa có hoặc đã được liên kết với chứng từ khác.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### re.loan.link.payment.wizard: Liên kết thanh toán: Hệ thống báo dòng báo cho đã được liên kết rồi thì phải làm sao?
Cách hỏi khác: Lỗi báo đã liên kết; Thông báo This advice line is already linked to a payment.
<đáp: Hệ thống báo lỗi này khi dòng báo cho đã được liên kết với một thanh toán khác. Xem mục Nút bấm và chức năng.>

#### re.loan.link.payment.wizard: Liên kết thanh toán: Tại sao hệ thống báo thanh toán không khớp với ghi chú?
Cách hỏi khác: Lỗi This payment does not match the note; Thanh toán không khớp ghi chú
<đáp: Hệ thống báo lỗi này khi kiểm tra thanh toán không khớp với ghi chú. Xem mục Nút bấm và chức năng.>

#### re.loan.link.payment.wizard: Liên kết thanh toán: Làm thế nào để biết nút Link đã thực hiện thành công?
Cách hỏi khác: Cách kiểm tra liên kết thành công; Nút Link chạy xong thì gì thay đổi?
<đáp: Sau khi bấm nút Link, trường Thanh toán được cập nhật giá trị mới. Hệ thống ghi lại thông báo vào nhật ký hoạt động. Xem mục Nút bấm và chức năng.>

#### re.loan.link.payment.wizard: Liên kết thanh toán: Có thể tự sửa các trường trong nhóm Advice không?
Cách hỏi khác: Có sửa được trường Advice không?; Chỉnh sửa trường Advice
<đáp: Không. Các trường trong nhóm Advice không thể chỉnh sửa thủ công ở bất kỳ trạng thái nào. Xem mục Sửa và xóa theo trạng thái.>

#### re.loan.link.payment.wizard: Liên kết thanh toán: Nút Link thực hiện những hành động gì?
Cách hỏi khác: Nút Link làm gì; Chức năng của nút Link
<đáp: Nút Link kiểm tra các điều kiện liên kết, gán thanh toán cho dòng báo cho và cập nhật thông tin liên kết trên thanh toán. Hệ thống ghi nhật ký hoạt động và cập nhật trường Thanh toán. Xem mục Nút bấm và chức năng.>

#### re.loan.link.payment.wizard: Liên kết thanh toán: Hệ thống kiểm tra những gì khi bấm nút Link?
Cách hỏi khác: Điều kiện bấm nút Link; Kiểm tra khi liên kết
Hệ thống kiểm tra dòng báo cho đã được liên kết với thanh toán chưa, thanh toán có khớp với ghi chú không, và thanh toán đã liên kết với giấy nhận nợ hoặc dòng báo cho khác chưa. Xem mục Nút bấm và chức năng.

#### re.loan.link.payment.wizard: Liên kết thanh toán: Ai có quyền thực hiện các thao tác liên kết thanh toán?
Cách hỏi khác: Ai được quyền làm; Phân quyền liên kết
Người dùng thuộc nhóm Người dùng khoản vay và Quản lý khoản vay có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến thanh toán khoản vay bổ sung. Xem mục Phân quyền.

#### re.loan.link.payment.wizard: Liên kết thanh toán: Trường Thanh toán được tự động điền khi nào?
Cách hỏi khác: Thanh toán tự điền lúc nào; Tự động điền Thanh toán
Hệ thống điền Thanh toán khi người dùng chọn hoặc đổi trường Advice line. Xem mục Giá trị tự động điền.

#### re.loan.link.payment.wizard: Liên kết thanh toán: Nút Link có tác động gì đến dữ liệu?
Cách hỏi khác: Nút Link làm gì; Kết quả bấm Link
Nút Link cập nhật giá trị trường Thanh toán, ghi thông báo vào nhật ký hoạt động và sinh chứng từ ở trạng thái chưa xác định [?]. Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
1. Người dùng chọn các khoản thanh toán cần liên kết.
2. Nhấn nút Link để thực hiện liên kết.
3. Hệ thống cập nhật trường Thanh toán dựa trên dữ liệu được chọn.

Bảng chuyển trạng thái
| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
|---|---|---|---|---|
| - | - | **Link** | - | - |

## Hướng dẫn thao tác

1. Nhấn nút Link để thực hiện liên kết thanh toán.
2. Hệ thống yêu cầu nhập các thông tin sau:
   - Advice
   - Advice line
   - Thanh toán
3. Nhấn xác nhận để hoàn tất.

Kết quả: Hệ thống cập nhật trường Thanh toán dựa trên dữ liệu từ nút Link.

> **Lưu ý:** Các trường **Advice**, **Advice line** và **Thanh toán** là các trường bắt buộc phải nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản liên kết thanh toán cho dòng báo cho

Người dùng thực hiện liên kết một khoản thanh toán cho dòng báo cho cụ thể.

Các bước thực hiện:
1. Người dùng chọn dòng báo cho và thanh toán cần liên kết.
2. Người dùng nhấn nút Link.
3. Hệ thống kiểm tra các điều kiện sau:
   - Kiểm tra dòng báo cho đã được liên kết với thanh toán chưa.
   - Kiểm tra thanh toán có khớp với ghi chú không.
   - Kiểm tra thanh toán đã liên kết với một giấy nhận nợ khác chưa.
   - Kiểm tra thanh toán đã liên kết với một dòng báo cho khác chưa.
4. Nếu các điều kiện kiểm tra hợp lệ, hệ thống thực hiện:
   - Gán thanh toán cho dòng báo cho.
   - Cập nhật thông tin liên kết trên thanh toán.
   - Ghi thông báo vào nhật ký hoạt động.

Kết quả:
- Trường Thanh toán thay đổi giá trị.
- Hệ thống sinh chứng từ ở trạng thái chưa xác định [?].
- Hệ thống ghi bút toán Nợ/Có dựa trên các trường cấu hình (không tự điền số tài khoản).

Số liệu minh họa:
- Giả sử người dùng chọn dòng báo cho có giá trị A và thanh toán có giá trị B.
- Sau khi nhấn Link, trường Thanh toán của dòng báo cho sẽ hiển thị giá trị B.
- Bút toán được ghi nhận với tài khoản lấy từ trường cấu hình tương ứng.

> **Lưu ý:** Nếu dòng báo cho đã được liên kết với thanh toán, hệ thống báo "This advice line is already linked to a payment."
> **Lưu ý:** Nếu thanh toán không khớp với ghi chú, hệ thống báo "This payment does not match the note."
> **Lưu ý:** Nếu thanh toán đã liên kết với một giấy nhận nợ khác, hệ thống báo "Payment [tên thanh toán] is already linked to another promissory note."
> **Lưu ý:** Nếu thanh toán đã liên kết với một dòng báo cho khác, hệ thống báo "Payment [tên thanh toán] is already linked to another advice line."

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Advice | Advice | Chọn lời khuyên cho giao dịch. | Tùy chỉnh Xboss |
| Advice line | Advice line | Chọn dòng lời khuyên. | Tùy chỉnh Xboss |
| Allowed Payment Ids | Allowed Payment Ids | Chọn các phương thức thanh toán được phép. | Tùy chỉnh Xboss |
| Thanh toán | Payment | Chọn phương thức thanh toán. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Advice | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Advice line | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Allowed Payment Ids | Tự tính | tự tính từ Advice line | - | Luôn sửa được |
| Thanh toán | Người dùng nhập | điền khi đổi Advice line | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền


Khi chọn hoặc đổi trường trên form:
- Khi đổi Advice line: hệ thống điền Thanh toán

Khi bấm nút:
- Link: ghi Thanh toán

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Link | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Link
- Kích hoạt: nút Link trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Chọn dòng báo cho và thanh toán. Thiếu thì hệ thống báo "Choose an advice line and a payment."
- Các bước xử lý:
  1. Kiểm tra dòng báo cho đã được liên kết với thanh toán chưa. Nếu rồi, hệ thống báo "This advice line is already linked to a payment."
  2. Kiểm tra thanh toán có khớp với ghi chú không. Nếu không khớp, hệ thống báo "This payment does not match the note."
  3. Kiểm tra thanh toán đã liên kết với một giấy nhận nợ khác chưa. Nếu rồi, hệ thống báo "Payment [tên thanh toán] is already linked to another promissory note."
  4. Kiểm tra thanh toán đã liên kết với một dòng báo cho khác chưa. Nếu rồi, hệ thống báo "Payment [tên thanh toán] is already linked to another advice line."
  5. Gán thanh toán cho dòng báo cho.
  6. Cập nhật thông tin liên kết trên thanh toán.
  7. Ghi thông báo vào nhật ký hoạt động.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Thanh toán đổi giá trị; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Link | "Choose an advice line and a payment." | [?] |
| Bấm nút Link | "This advice line is already linked to a payment." | [?] |
| Bấm nút Link | "This payment does not match the note." | [?] |
| Bấm nút Link | "Payment %s is already linked to another promissory note." | [?] |
| Bấm nút Link | "Payment %s is already linked to another advice line." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Advice | Tất cả các trạng thái | Không sửa tay |
| - | - | - |

Chi tiết điều kiện:
- Các trường trong nhóm Advice không thể chỉnh sửa thủ công ở bất kỳ trạng thái nào.
- Chưa xác định [?] điều kiện thêm hoặc xóa dữ liệu.
- Chưa xác định [?] trạng thái cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| loan user | có | có | có | có |
| loan manager | có | có | có | có |

Hệ thống phân quyền dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng khoản vay và Quản lý khoản vay có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến thanh toán khoản vay bổ sung.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền trên mô hình và quy tắc lọc. Đối với dữ liệu đa công ty, mô hình không có trường công ty và không có quy tắc lọc theo công ty [?].

Các trường, nút và menu không bị ẩn theo nhóm [?]. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền khi cần thiết [?]. Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/re_loan_link_payment_wizard.md](../../_tech/ke_toan_tai_chinh/re_loan_link_payment_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
