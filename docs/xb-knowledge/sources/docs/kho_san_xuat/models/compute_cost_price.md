---
title: stock.history.avg.cost
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: stock.history.avg.cost
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# stock.history.avg.cost

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng ghi nhận lịch sử giá bình quân của sản phẩm và cập nhật giá trị dựa trên biến động tồn kho.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Hệ thống ghi nhận lịch sử giá bình quân của sản phẩm và cập nhật giá trị dựa trên biến động tồn kho.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### stock.history.avg.cost: Chứng từ lịch sử giá bình quân: Làm thế nào để tạo mới chứng từ lịch sử giá bình quân?
Cách hỏi khác: Cách tạo mới; Các bước tạo chứng từ?
Người dùng nhập các thông tin bắt buộc gồm Công ty, Ngày, Sản phẩm, Đơn vị tính và nhấn nút lưu.
Xem mục Tạo mới.

#### stock.history.avg.cost: Đơn vị tính và Đơn vị tiền tệ có thể chỉnh sửa không?
Cách hỏi khác: Có sửa được Uom Id và Currency không?; Đơn vị tính và tiền tệ có cho sửa không?
Các trường này không cho sửa tay vì hệ thống tự tính hoặc tự lấy.
Xem mục Sửa và xóa theo trạng thái.

#### stock.history.avg.cost: Ai có quyền xem và chỉnh sửa lịch sử giá vốn?
Cách hỏi khác: Ai được phép làm việc với dữ liệu này?; Phân quyền cho nhóm tính toán giá vốn như thế nào?
Người dùng thuộc nhóm tính toán giá vốn được quyền xem, tạo, sửa và xóa dữ liệu lịch sử giá vốn. Hệ thống áp dụng quy tắc lọc bản ghi để người dùng chỉ thấy dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào.
Xem mục Phân quyền.

#### stock.history.avg.cost: Quản lý kế toán có quyền gì trong chức năng này?
Cách hỏi khác: Vai trò Quản lý kế toán có quyền gì?; Quản lý kế toán có được truy cập không?
Vai trò Quản lý kế toán có quyền truy cập vào nhóm tính toán giá vốn do kế thừa nhóm. Các quyền khác chưa xác định [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Truy cập vào menu Invoicing ‣ Accounting ‣ COGS Computation ‣ Product Cost để thực hiện cấu hình.

Các danh mục cần khai báo trước bao gồm:
- Công ty
- Sản phẩm
- Uom Id
- Đơn vị tiền tệ
- Kho hàng

Số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Hệ thống ghi nhận lịch sử giá bình quân của sản phẩm.
- Hệ thống cập nhật giá trị dựa trên các biến động tồn kho.
- Hệ thống lưu trữ dữ liệu lịch sử để phục vụ việc theo dõi biến động giá.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu [?] để chọn chức năng tạo mới.
2. Nhập các thông tin bắt buộc:
   - Công ty
   - Ngày
   - Sản phẩm
   - Đơn vị tính
3. Nhấn nút lưu để tạo chứng từ.
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản cập nhật giá bình quân khi nhập kho
Hệ thống ghi nhận lịch sử giá bình quân của sản phẩm khi có biến động tồn kho.
1. Người dùng thực hiện nhập kho sản phẩm.
2. Hệ thống ghi nhận lịch sử giá bình quân của sản phẩm.
3. Hệ thống cập nhật giá trị dựa trên các biến động tồn kho.
4. Hệ thống lưu trữ dữ liệu lịch sử để phục vụ việc theo dõi biến động giá.
Hệ thống tự điền các trường dữ liệu lịch sử dựa trên biến động tồn kho.
Chứng từ được sinh là bản ghi lịch sử giá bình quân.
Bút toán Nợ/Có: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (10 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Active | Active | Kích hoạt hoặc vô hiệu hóa bản ghi. | Tùy chỉnh Xboss |
| Company | Company | Chọn công ty quản lý bản ghi. | Tùy chỉnh Xboss |
| Date | Date | Ngày thực hiện giao dịch. | Tùy chỉnh Xboss |
| Product | Product | Sản phẩm được nhập hoặc xuất. | Tùy chỉnh Xboss |
| Inventory Quantity | Inventory Quantity | Số lượng hàng hóa. | Tùy chỉnh Xboss |
| Uom Id | Uom Id | Đơn vị tính của sản phẩm. | Tùy chỉnh Xboss |
| Currency | Currency | Nhận diện loại tiền tệ. | Tùy chỉnh Xboss |
| Cost Unit | Cost Unit | Đơn giá nhập hàng. | Tùy chỉnh Xboss |
| Total Value | Total Value | Tổng giá trị hàng hóa. | Tùy chỉnh Xboss |
| Warehouse | Warehouse | nhập hàng vào kho nào. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Active | Tự lấy | lấy từ Product | - | Luôn sửa được |
| Company | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Date | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Product | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Inventory Quantity | Hệ thống điền | - | - | Không sửa tay |
| Uom Id | Tự lấy | lấy từ Product | Luôn bắt buộc | Không sửa tay (tự tính hoặc tự lấy) |
| Currency | Tự lấy | lấy từ Company | Luôn bắt buộc | Không sửa tay (tự tính hoặc tự lấy) |
| Cost Unit | Hệ thống điền | - | - | Không sửa tay |
| Total Value | Hệ thống điền | - | - | Không sửa tay |
| Warehouse | Hệ thống điền | - | - | Không sửa tay |



## Giá trị tự động điền

Lúc tạo mới:
- Company: mặc định tính lúc tạo mới [Code]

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

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Company | Tất cả trạng thái | Không sửa tay |
| Date | Tất cả trạng thái | Không sửa tay |
| Product | Tất cả trạng thái | Không sửa tay |
| Inventory Quantity | Tất cả trạng thái | Không sửa tay |
| Uom Id | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Currency | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Cost Unit | Tất cả trạng thái | Không sửa tay |
| Total Value | Tất cả trạng thái | Không sửa tay |
| Warehouse | Tất cả trạng thái | Không sửa tay |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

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
| COGS Computation | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm tính toán giá vốn được quyền xem, tạo, sửa và xóa dữ liệu lịch sử giá vốn.

Quy tắc lọc bản ghi áp dụng cho mọi người thuộc nhóm này cho phép chỉ thấy dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Hệ thống kiểm tra quyền truy cập mẫu dữ liệu dựa trên nhóm người dùng và các quy tắc lọc toàn cục. Đối với dữ liệu đa công ty, mẫu dữ liệu có trường công ty và áp dụng quy tắc lọc theo công ty.

Các trường, nút và menu không được hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò Quản lý kế toán có quyền truy cập vào nhóm tính toán giá vốn do kế thừa nhóm. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-004 | Trường Trạng thái hoạt động không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/stock_history_avg_cost.md#trường) | Giữ nguyên vì trường này không cần hiển thị trên giao diện. |
| HT-KT-005 | Trường Tiền tệ không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/stock_history_avg_cost.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/stock_history_avg_cost.md](../../_tech/ke_toan_tai_chinh/stock_history_avg_cost.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
