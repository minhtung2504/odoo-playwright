---
title: re.loan.bank.advice
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: re.loan.bank.advice
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# re.loan.bank.advice

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này không có trường trạng thái.
- [Ai thao tác](#phân-quyền): nhóm quyền kế toán hóa đơn và nhóm account readonly
- [Quy trình](#quy-trình): Nhấn nút Xem số lượng thanh toán khi Payment Count là 0 và Nhấn nút Xem số lượng bút toán khi Move Count là 0
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): nút Xem thanh toán và nút Xem danh sách bút toán thanh toán
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### re.loan.bank.advice: Chứng từ giải ngân ngân hàng: Nút Xem danh sách bút toán thanh toán trên chứng từ có tác dụng gì?
Cách hỏi khác: Nút xem bút toán làm gì?; Xem danh sách bút toán là gì?
Nút này mở cửa sổ xem danh sách các bút toán liên quan đến chứng từ thanh toán của các dòng ghi sổ. Nếu chỉ có duy nhất một bút toán, hệ thống tự động hiển thị giao diện biểu mẫu của bút toán đó. Xem mục Nút bấm và chức năng.

#### re.loan.bank.advice: Chứng từ giải ngân ngân hàng: Cần điều kiện gì để xem số lượng thanh toán?
Cách hỏi khác: Điều kiện xem thanh toán là gì?; Cần gì để xem thanh toán?
Số lượng thanh toán phải bằng 0. Xem mục Nút bấm và chức năng.

#### re.loan.bank.advice: Chứng từ giải ngân ngân hàng: Cần điều kiện gì để xem số lượng bút toán?
Cách hỏi khác: Điều kiện xem bút toán là gì?; Cần gì để xem bút toán?
Move Count phải bằng 0. Xem mục Nút bấm và chức năng.

#### re.loan.bank.advice: Chứng từ giải ngân ngân hàng: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có tự động điền gì không?; Có thông tin tự động điền không?
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

#### re.loan.bank.advice: Chứng từ giải ngân ngân hàng: Ai có quyền thực hiện các chức năng trên chứng từ này?
Cách hỏi khác: Quyền thực hiện; phân quyền chức năng
Hiện tại chưa xác định [?] vai trò nào có quyền thực hiện các chức năng cụ thể do thiếu dữ kiện về quyền mẫu dữ liệu và quy tắc lọc bản ghi.
Xem mục Phân quyền.

#### re.loan.bank.advice: Chứng từ giải ngân ngân hàng: Làm thế nào để xem danh sách bút toán của các dòng ghi sổ?
Cách hỏi khác: Xem bút toán; xem danh sách bút toán
Hệ thống xác định các bút toán liên quan đến chứng từ thanh toán của các dòng ghi sổ và mở cửa sổ xem danh sách các bút toán này. Nếu chỉ có duy nhất một bút toán, hệ thống tự động hiển thị giao diện biểu mẫu của bút toán đó.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

không có

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Xem số lượng thanh toán bằng cách nhấn nút Payment Count là 0.
2. Xem số lượng bút toán bằng cách nhấn nút Move Count là 0.
3. Liên kết thanh toán hiện có bằng cách nhấn nút theo điều kiện trên màn hình.

> **Lưu ý:** Các điều kiện cụ thể cho nút **theo điều kiện trên màn hình** chưa xác định [?].

## Hướng dẫn thao tác

1. Nhấn nút Liên kết thanh toán hiện có.
2. Thực hiện theo điều kiện trên màn hình.
Kết quả: Hệ thống thực hiện liên kết thanh toán hiện có.

### Xem số lượng thanh toán
1. Nhấn nút Xem số lượng thanh toán khi Payment Count là 0.
Kết quả: Hệ thống hiển thị thông tin thanh toán.

### Xem số lượng bút toán
1. Nhấn nút Xem số lượng bút toán khi Move Count là 0.
Kết quả: Hệ thống hiển thị thông tin bút toán.

## Kịch bản minh họa

Kịch bản này mô tả việc kiểm tra các thanh toán liên quan đến các dòng của chứng từ giải ngân ngân hàng.

1. Người dùng mở chứng từ giải ngân ngân hàng có số lượng thanh toán bằng 0.
2. Người dùng nhấn nút Xem thanh toán.
3. Hệ thống lấy danh sách các thanh toán liên quan đến các dòng của chứng từ giải ngân ngân hàng.
4. Hệ thống mở cửa sổ hiển thị danh sách thanh toán đã lọc.
5. Nếu danh sách thanh toán chỉ có duy nhất 1 bản ghi, hệ thống hiển thị trực tiếp vào giao diện biểu mẫu của thanh toán đó.

Số liệu minh họa:
- Chứng từ giải ngân ngân hàng có 1 dòng với ID thanh toán là 101.
- Hệ thống hiển thị thanh toán 101.

Kết quả:
- Hệ thống mở cửa sổ hiển thị thanh toán.
- Không có chứng từ mới được sinh ra.
- Bút toán Nợ/Có được xác định theo trường cấu hình.

### Xem danh sách bút toán thanh toán trên chứng từ

Kịch bản này mô tả việc kiểm tra các bút toán liên quan đến chứng từ thanh toán của các dòng ghi sổ.

1. Người dùng mở chứng từ có số lượng bút toán bằng 0.
2. Người dùng nhấn nút Xem danh sách bút toán thanh toán trên chứng từ.
3. Hệ thống xác định các bút toán liên quan đến chứng từ thanh toán của các dòng ghi sổ.
4. Hệ thống mở cửa sổ xem danh sách các bút toán này.
5. Nếu chỉ có duy nhất một bút toán, hệ thống tự động hiển thị giao diện biểu mẫu của bút toán đó.

Số liệu minh họa:
- Chứng từ có 1 dòng ghi sổ liên quan đến 1 bút toán duy nhất.
- Hệ thống hiển thị giao diện biểu mẫu của bút toán đó.

Kết quả:
- Hệ thống mở cửa sổ hiển thị danh sách bút toán.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Payment Count | Payment Count | - | Tùy chỉnh Xboss |
| Move Count | Move Count | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Payment Count | Tự tính | tự tính | - | Luôn sửa được |
| Move Count | Tự tính | tự tính | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_view_payments | ẩn khi Payment Count là 0 | account invoice | Tùy chỉnh Xboss | có |
| action_view_payment_moves | ẩn khi Move Count là 0 | account readonly | Tùy chỉnh Xboss | có |
| action_link_existing_payment | ẩn khi theo điều kiện trên màn hình | account invoice | - | có |

- Kích hoạt: nút Xem thanh toán trên Chứng từ giải ngân ngân hàng
- Ai được chạy: nhóm quyền kế toán hóa đơn. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: số lượng thanh toán bằng 0.
- Các bước xử lý:
  1. Hệ thống lấy danh sách các thanh toán liên quan đến các dòng của chứng từ giải ngân ngân hàng.
  2. Hệ thống xác định hành động mở cửa sổ hiển thị danh sách thanh toán.
  3. Hệ thống lọc danh sách thanh toán theo danh sách ID thanh toán thu thập được.
  4. Nếu danh sách thanh toán chỉ có duy nhất 1 bản ghi, hệ thống thiết lập hiển thị trực tiếp vào giao diện biểu mẫu của thanh toán đó.
- Dữ liệu tự lấy: danh sách thanh toán lấy từ các dòng của chứng từ giải ngân ngân hàng
- Kết quả: mở cửa sổ hiển thị thanh toán; không có chứng từ mới được sinh ra; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem danh sách bút toán thanh toán trên chứng từ
- Ai được chạy: nhóm account readonly. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Move Count là 0.
- Các bước xử lý:
  1. Hệ thống xác định các bút toán liên quan đến chứng từ thanh toán của các dòng ghi sổ.
  2. Hệ thống mở cửa sổ xem danh sách các bút toán này.
  3. Nếu chỉ có duy nhất một bút toán, hệ thống tự động hiển thị giao diện biểu mẫu của bút toán đó.
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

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

Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống áp dụng quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền. Hiện tại chưa xác định [?] vai trò nào có quyền thực hiện các chức năng cụ thể do thiếu dữ kiện về quyền mẫu dữ liệu và quy tắc lọc bản ghi.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/re_loan_bank_advice.md](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
