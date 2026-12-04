---
title: asset.sell.wizard
linh_vuc: Kế toán – Tài sản cố định
loai: wizard
model: asset.sell.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# asset.sell.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ bán tài sản
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhấn nút Sell để thực hiện chức năng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Sell kiểm tra số lượng tài sản và ngày hóa đơn trước khi thực hiện quy trình bán tài sản
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi chọn nhiều tài sản hoặc ngày hóa đơn trước ngày kế toán đầu tiên
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### asset.sell.wizard: Bán tài sản: Tại sao hệ thống báo lỗi khi nhập ngày hóa đơn bán hàng?
Cách hỏi khác: Lỗi ngày hóa đơn bán hàng; Ngày hóa đơn không hợp lệ
Hệ thống báo lỗi nếu ngày hóa đơn bán hàng trước ngày kế toán đầu tiên của tài sản. Xem mục Nút bấm và chức năng.

#### asset.sell.wizard: Bán tài sản: Nhấn nút Sell thì hệ thống thực hiện những gì?
Cách hỏi khác: Nút Sell làm gì; Quy trình nút Sell
Hệ thống kiểm tra số lượng tài sản được chọn, xác định ngày kế toán đầu tiên và kiểm tra các ngày liên quan trước khi gọi quy trình bán tài sản. Sau khi thực hiện, trạng thái tài sản chuyển sang đã bán và hệ thống sinh bút toán Nợ/Có theo trường cấu hình. Xem mục Nút bấm và chức năng.

#### asset.sell.wizard: Bán tài sản: Khi nhấn nút Sell, hệ thống lấy ngày gì làm mặc định?
Cách hỏi khác: Ngày mặc định khi tạo mới
Hệ thống mặc định lấy ngày hiện tại cho trường Ngày dừng trích khấu hao và Ngày hóa đơn bán hàng. Xem mục Giá trị tự động điền.

#### asset.sell.wizard: Thanh lý tài sản: Hệ thống báo lỗi gì khi chọn nhiều tài sản để bán?
Cách hỏi khác: Lỗi khi bán nhiều tài sản; Báo lỗi gì khi chọn nhiều tài sản?
Hệ thống báo "You may only sell one asset at a time". Xem mục Quy tắc chặn.

#### asset.sell.wizard: Thanh lý tài sản: Hệ thống báo lỗi gì khi ngày dừng khấu hao trước ngày kế toán?
Cách hỏi khác: Lỗi ngày dừng khấu hao; Báo lỗi gì khi ngày dừng khấu hao không hợp lệ?
Hệ thống báo "The stopped depreciating date cannot be set before the first accounting date!". Xem mục Quy tắc chặn.

#### asset.sell.wizard: Thanh lý tài sản: Hệ thống báo lỗi gì khi ngày hóa đơn trước ngày kế toán?
Cách hỏi khác: Lỗi ngày hóa đơn; Báo lỗi gì khi ngày hóa đơn không hợp lệ?
Hệ thống báo "The sales invoice date cannot be set before the first accounting date!". Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: không có.
Danh mục cần khai báo trước:
- Tài sản

Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
Nhấn nút Sell để thực hiện chức năng.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Sell** | - | - |

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Sell** [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Bán tài sản

1. Chọn tài sản cần bán từ danh sách.
2. Nhập ngày dừng trích khấu hao vào trường Stopped Depreciating Date.
3. Chọn tài sản từ trường Tài sản.
4. Nhấn nút Sell.

Kết quả: Hệ thống thực hiện quy trình bán tài sản. Các bước xử lý sau khi nhấn nút chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Bán tài sản đơn lẻ
Kịch bản này mô tả việc bán một tài sản đơn lẻ với các ngày hợp lệ.

1. Người dùng chọn một tài sản và nhấn nút Sell.
2. Hệ thống kiểm tra số lượng tài sản được chọn.
3. Hệ thống xác định ngày kế toán đầu tiên của tài sản dựa trên cấu hình ngày kế toán.
4. Hệ thống kiểm tra ngày dừng khấu hao và ngày hóa đơn bán hàng so với ngày kế toán đầu tiên.
5. Hệ thống thực hiện quy trình bán tài sản với các tham số ngày dừng khấu hao và ngày hóa đơn bán hàng mới.
6. Trạng thái tài sản chuyển sang đã bán.
7. Hệ thống sinh bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Tài sản: Máy tính xách tay
- Ngày dừng khấu hao: 31/12/2023
- Ngày hóa đơn bán hàng: 01/01/2024
- Ngày kế toán đầu tiên: 01/01/2023

Bút toán:
- Nợ: Tài khoản lấy từ trường cấu hình
- Có: Tài khoản lấy từ trường cấu hình

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Sell** [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tài sản | Asset | Chọn tài sản cố định. | Tùy chỉnh Xboss |
| Stopped Depreciating Date | Stopped Depreciating Date | Ngày dừng trích khấu hao. | Tùy chỉnh Xboss |
| Sales Invoice Date | Sales Invoice Date | Ngày xuất hóa đơn bán hàng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tài sản | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Stopped Depreciating Date | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Luôn sửa được |
| Sales Invoice Date | Người dùng nhập | mặc định fields.Date.today | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Stopped Depreciating Date: mặc định fields.Date.today
- Sales Invoice Date: mặc định fields.Date.today

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Sell | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Sell
- Kích hoạt: nút Sell trên cửa sổ bán tài sản
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Chỉ được chọn một tài sản để bán. Nếu chọn nhiều hơn một tài sản, hệ thống báo "You may only sell one asset at a time"
  - Ngày dừng khấu hao không được trước ngày kế toán đầu tiên. Nếu vi phạm, hệ thống báo "The stopped depreciating date cannot be set before the first accounting date!"
  - Ngày hóa đơn bán hàng không được trước ngày kế toán đầu tiên. Nếu vi phạm, hệ thống báo "The sales invoice date cannot be set before the first accounting date!"
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng tài sản được chọn trong ngữ cảnh hiện tại.
  2. Hệ thống xác định ngày kế toán đầu tiên của tài sản dựa trên cấu hình ngày kế toán (nếu là thủ công thì lấy ngày kế toán đầu tiên, nếu không thì lấy ngày của tài sản).
  3. Hệ thống kiểm tra ngày dừng khấu hao và ngày hóa đơn bán hàng so với ngày kế toán đầu tiên.
  4. Hệ thống gọi quy trình bán tài sản với các tham số ngày dừng khấu hao và ngày hóa đơn bán hàng mới.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái tài sản chuyển sang đã bán; sinh bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Sell | "You may only sell one asset at a time" | [?] |
| Bấm nút Sell | "The stopped depreciating date cannot be set before the first accounting date!" | [?] |
| Bấm nút Sell | "The sales invoice date cannot be set before the first accounting date!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tài sản | - | Không sửa tay |

Chi tiết điều kiện:
- Cho phép thêm mới khi trạng thái là chưa xác định [?].
- Cho phép xóa khi trạng thái là chưa xác định [?].
- Cho phép xóa chứng từ khi trạng thái là chưa xác định [?].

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
| asset manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và mẫu dữ liệu có trường công ty. Hiện tại, mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Nhóm Quản lý tài sản có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu thanh lý tài sản. Các quyền khác cho các vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/asset_sell_wizard.md](../../_tech/ke_toan_tai_chinh/asset_sell_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
