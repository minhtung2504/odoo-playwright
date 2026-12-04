---
title: purchase.order.wizard
linh_vuc: Dự án & Thi công
loai: wizard
model: purchase.order.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# purchase.order.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này không có trường trạng thái
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Nhấn nút Create để khởi tạo đơn hàng và thực hiện các thao tác nghiệp vụ tiếp theo
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Create lấy danh sách nhà cung cấp và sản phẩm để tạo đơn mua hàng với các thông tin từ nhà cung cấp
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### purchase.order.wizard: Đơn mua hàng: Hệ thống lấy đơn giá sản phẩm từ đâu khi tạo đơn mua hàng?
Cách hỏi khác: Đơn giá sản phẩm lấy từ đâu?; Giá sản phẩm tự động lấy từ đâu?
Hệ thống lấy đơn giá từ trường Giá tiêu chuẩn của sản phẩm.
Xem mục Nút bấm và chức năng.

#### purchase.order.wizard: Đơn mua hàng: Hệ thống xác định tiền tệ của đơn mua hàng như thế nào?
Cách hỏi khác: Tiền tệ đơn hàng lấy từ đâu?; Cách hệ thống xác định tiền tệ?
Hệ thống xác định từ trường Tiền tệ mua hàng của nhà cung cấp hoặc tiền tệ của công ty người dùng.
Xem mục Nút bấm và chức năng.

#### purchase.order.wizard: Đơn mua hàng: Các thông tin nào được tự động điền khi tạo mới đơn hàng?
Cách hỏi khác: Trường nào tự động điền?; Khi tạo mới có trường nào tự điền không?
Trường Product Lines tự điền lúc tạo mới.
Xem mục Giá trị tự động điền.

#### purchase.order.wizard: Đơn mua hàng: Hệ thống lấy điều kiện thanh toán và vị trí tài chính từ đâu?
Cách hỏi khác: Điều kiện thanh toán lấy từ đâu?; Vị trí tài chính lấy từ đâu?
Hệ thống lấy điều kiện thanh toán từ trường Điều kiện thanh toán của nhà cung cấp và vị trí tài chính từ nhà cung cấp.
Xem mục Nút bấm và chức năng.

#### purchase.order.wizard: Đơn mua hàng: Tại sao không thể lưu đơn hàng nếu chưa nhập thông tin nhà cung cấp?
Cách hỏi khác: Tại sao hệ thống báo lỗi khi thiếu nhà cung cấp?; Tại sao phải nhập Suppliers?
Hệ thống yêu cầu nhập trường Suppliers trước khi lưu.
Xem mục Tạo mới.

#### purchase.order.wizard: Đơn mua hàng: Ngày dự kiến của sản phẩm được xác định như thế nào?
Cách hỏi khác: Ngày dự kiến lấy từ đâu?
Hệ thống lấy ngày hiện tại làm Ngày dự kiến.
Xem mục Nút bấm và chức năng.

#### purchase.order.wizard: Đơn mua hàng: Đơn giá sản phẩm khi tạo đơn mua hàng lấy từ đâu?
Cách hỏi khác: Giá sản phẩm lấy từ đâu?
Hệ thống lấy từ Giá tiêu chuẩn của sản phẩm.
Xem mục Nút bấm và chức năng.

#### purchase.order.wizard: Đơn mua hàng: Các dòng sản phẩm được tự động điền như thế nào?
Cách hỏi khác: Product Lines tự điền thế nào?
Hệ thống tự điền Product Lines lúc tạo mới.
Xem mục Giá trị tự động điền.

#### purchase.order.wizard: Đơn mua hàng: Ai có quyền thực hiện chức năng tạo đơn mua hàng?
Cách hỏi khác: Ai được phép tạo đơn?
Chưa xác định [?].
Xem mục Các trường.

#### purchase.order.wizard: Đơn mua hàng: Hệ thống có liên kết sang phân hệ kế toán hay kho không?
Cách hỏi khác: Có ghi sổ sang phân hệ khác không?
Chưa xác định [?].
Xem mục Các trường.

## Cấu hình trước khi dùng

không có

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Nhấn nút Create để khởi tạo đơn hàng.
2. Thực hiện các thao tác nghiệp vụ tiếp theo trên đơn hàng.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Nhấn nút Create.
2. Nhập thông tin vào trường Suppliers.
3. Hệ thống yêu cầu nhập trường Suppliers trước khi lưu.
Kết quả: Tạo mới chứng từ thành công.

## Kịch bản minh họa

Kịch bản này mô tả việc hệ thống tự động tạo đơn mua hàng dựa trên thông tin từ phiếu vận chuyển.

Các bước thực hiện:
1. Người dùng nhấn nút Create trên phiếu vận chuyển.
2. Hệ thống lấy danh sách nhà cung cấp từ trường Nhà cung cấp và danh sách sản phẩm từ trường Sản phẩm.
3. Hệ thống xác định các thông tin sau:
   - Tiền tệ: lấy từ Tiền tệ mua hàng của nhà cung cấp hoặc Tiền tệ của công ty người dùng.
   - Điều kiện thanh toán: lấy từ Điều kiện thanh toán của nhà cung cấp.
   - Vị trí tài chính: lấy từ Nhà cung cấp.
4. Hệ thống tạo đơn mua hàng với các thông tin:
   - Đối tác: Nhà cung cấp
   - Công ty: Công ty của nhà cung cấp
   - Tiền tệ: Tiền tệ mua hàng của nhà cung cấp hoặc Tiền tệ của công ty người dùng
   - Nguồn gốc: Tên của phiếu vận chuyển
   - Điều kiện thanh toán: Điều kiện thanh toán của nhà cung cấp
   - Vị trí tài chính: Vị trí tài chính của nhà cung cấp
5. Hệ thống tạo các dòng sản phẩm cho đơn mua hàng với các thông tin:
   - Sản phẩm: Sản phẩm
   - Tên: Tên sản phẩm
   - Số lượng sản phẩm: Số lượng
   - Đơn vị tính sản phẩm: Đơn vị tính
   - Ngày dự kiến: Ngày hiện tại
   - Đơn giá: Giá tiêu chuẩn của sản phẩm
   - Đơn hàng: Liên kết với đơn mua hàng vừa tạo
6. Hệ thống cập nhật danh sách đơn mua hàng vào phiếu vận chuyển.

Số liệu minh họa:
- Nhà cung cấp: Nhà cung cấp A
- Sản phẩm: Sản phẩm B
- Số lượng: 10
- Giá tiêu chuẩn của sản phẩm: 100.000
- Tiền tệ mua hàng của nhà cung cấp: VND
- Điều kiện thanh toán của nhà cung cấp: Thanh toán ngay
- Vị trí tài chính của nhà cung cấp: Kho A

Kết quả:
- Hệ thống sinh ra đơn mua hàng ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Suppliers | Suppliers | Chọn danh sách nhà cung cấp. | Tùy chỉnh Xboss |
| Product Lines | Product Lines | Chọn danh sách các dòng sản phẩm. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Suppliers | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Product Lines | Người dùng nhập | tự điền lúc tạo mới | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Product Lines: tự điền lúc tạo mới

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Create
- Kích hoạt: nút Create trên phiếu yêu cầu mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách nhà cung cấp từ trường Nhà cung cấp
  2. Hệ thống lấy danh sách sản phẩm từ trường Sản phẩm
  3. Hệ thống xác định đơn vị tiền tệ từ trường Tiền tệ mua hàng của nhà cung cấp hoặc tiền tệ của công ty người dùng
  4. Hệ thống xác định điều kiện thanh toán từ trường Điều kiện thanh toán của nhà cung cấp
  5. Hệ thống xác định vị trí tài chính từ nhà cung cấp
  6. Hệ thống tạo đơn mua hàng với các thông tin:
     - Đối tác: Nhà cung cấp
     - Công ty: Công ty của nhà cung cấp
     - Tiền tệ: Tiền tệ mua hàng của nhà cung cấp hoặc tiền tệ của công ty người dùng
     - Nguồn gốc: Tên của phiếu vận chuyển
     - Điều kiện thanh toán: Điều kiện thanh toán của nhà cung cấp
     - Vị trí tài chính: Vị trí tài chính của nhà cung cấp
  7. Hệ thống tạo các dòng sản phẩm cho đơn mua hàng với các thông tin:
     - Sản phẩm: Sản phẩm
     - Tên: Tên sản phẩm
     - Số lượng sản phẩm: Số lượng
     - Đơn vị tính sản phẩm: Đơn vị tính
     - Ngày dự kiến: Ngày hiện tại
     - Đơn giá: Giá tiêu chuẩn của sản phẩm
     - Đơn hàng: Liên kết với đơn mua hàng vừa tạo
  8. Hệ thống cập nhật danh sách đơn mua hàng vào phiếu vận chuyển
- Dữ liệu tự lấy:
  - Tiền tệ lấy từ Tiền tệ mua hàng của nhà cung cấp hoặc Tiền tệ của công ty người dùng
  - Điều kiện thanh toán lấy từ Điều kiện thanh toán của nhà cung cấp
  - Vị trí tài chính lấy từ nhà cung cấp
  - Ngày dự kiến lấy từ ngày hiện tại
  - Đơn giá lấy từ Giá tiêu chuẩn của sản phẩm
- Kết quả: sinh đơn mua hàng ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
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

Thêm và xóa chứng từ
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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền như tạo yêu cầu mua hàng. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Product Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/purchase_order_wizard.md](../../_tech/du_an_thi_cong/purchase_order_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
