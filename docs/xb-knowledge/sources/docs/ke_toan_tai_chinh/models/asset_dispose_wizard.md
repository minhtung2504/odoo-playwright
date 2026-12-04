---
title: asset.dispose.wizard
linh_vuc: Kế toán – Tài sản cố định
loai: wizard
model: asset.dispose.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# asset.dispose.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ xử lý thanh lý tài sản
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản lý tài sản
- [Quy trình](#quy-trình): Nhấn nút Dispose để thực hiện xử lý
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Dispose yêu cầu chọn một tài sản và ngày thanh lý sau ngày kế toán đầu tiên
- [Chặn chính](#quy-tắc-chặn): Thông báo lỗi khi chọn nhiều tài sản hoặc ngày thanh lý trước ngày kế toán
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### asset.dispose.wizard: Thanh lý tài sản: Nút Dispose có tác dụng gì?
Cách hỏi khác: Nút Dispose làm gì; Chức năng nút Dispose
Hệ thống kiểm tra số lượng tài sản được chọn, xác định ngày kế toán đầu tiên và kiểm tra ngày thanh lý. Sau đó hệ thống gọi quy trình thanh lý tài sản với ngày thanh lý và trạng thái thanh lý được cập nhật. Xem mục Nút bấm và chức năng.

#### asset.dispose.wizard: Chứng từ xử lý thanh lý tài sản: Hệ thống có tự động điền ngày thanh lý không?
Cách hỏi khác: Ngày thanh lý mặc định là gì?
Ngày thanh lý mặc định là ngày hiện tại.
Xem mục Giá trị tự động điền

#### asset.dispose.wizard: Chứng từ xử lý thanh lý tài sản: Ai có quyền thực hiện thao tác thanh lý tài sản?
Cách hỏi khác: Quyền hạn của người dùng quản lý tài sản; Phân quyền thanh lý tài sản
Người dùng thuộc nhóm Quản lý tài sản có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến xử lý tài sản.
Xem mục Phân quyền

#### asset.dispose.wizard: Chứng từ xử lý thanh lý tài sản: Hệ thống báo lỗi gì khi chọn nhiều tài sản để thanh lý?
Cách hỏi khác: Lỗi chọn nhiều tài sản; Thông báo lỗi khi thanh lý
Hệ thống báo "You may only dispose one asset at a time" nếu số lượng tài sản chọn không bằng 1.
Xem mục Quy tắc chặn

#### asset.dispose.wizard: Chứng từ xử lý thanh lý tài sản: Hệ thống báo lỗi gì nếu ngày thanh lý trước ngày kế toán đầu tiên?
Cách hỏi khác: Lỗi ngày thanh lý; Thông báo lỗi ngày kế toán
Hệ thống báo "The disposed date cannot be set before the first accounting date!" nếu ngày thanh lý trước ngày kế toán đầu tiên.
Xem mục Quy tắc chặn

#### asset.dispose.wizard: Chứng từ xử lý thanh lý tài sản: Có thể sửa thông tin tài sản sau khi thanh lý không?
Cách hỏi khác: Chỉnh sửa tài sản sau thanh lý; Sửa thông tin tài sản
Trường Tài sản không cho phép sửa tay.
Xem mục Sửa và xóa theo trạng thái

## Cấu hình trước khi dùng

không có

không có

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình xử lý
Nhấn nút Dispose để thực hiện xử lý.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Dispose** | - | - |

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Dispose** [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Nhấn nút Dispose.
2. Chọn Tài sản.
3. Chọn Disposed Date.
4. Nhấn nút Dispose.

Kết quả: Hệ thống tạo mới chứng từ xử lý thanh lý tài sản.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản thanh lý tài sản đơn lẻ
Kịch bản này mô tả quá trình xử lý thanh lý một tài sản khi thỏa mãn các điều kiện hệ thống.

1. Người dùng chọn một tài sản và nhập ngày thanh lý.
2. Người dùng nhấn nút Dispose.
3. Hệ thống kiểm tra số lượng tài sản được chọn. Nếu chọn nhiều hơn một tài sản, hệ thống báo lỗi "You may only dispose one asset at a time".
4. Hệ thống xác định ngày kế toán đầu tiên của tài sản dựa trên cấu hình ngày kế toán.
5. Hệ thống kiểm tra ngày thanh lý. Nếu ngày thanh lý trước ngày kế toán đầu tiên, hệ thống báo lỗi "The disposed date cannot be set before the first accounting date!".
6. Hệ thống gọi quy trình thanh lý tài sản với ngày thanh lý và trạng thái thanh lý được cập nhật.
7. Hệ thống sinh chứng từ và ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Số lượng tài sản chọn: 1
- Ngày thanh lý: 31/12/2023
- Ngày kế toán đầu tiên: 01/01/2023
- Bút toán: Tài khoản Nợ và Có được lấy từ các trường cấu hình tương ứng trên hệ thống.

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Dispose** [?].
> **Lưu ý:** Dữ liệu tự lấy và kết quả cụ thể sau khi thực hiện chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tài sản | Asset | Chọn tài sản được thanh lý. | Tùy chỉnh Xboss |
| Disposed Date | Disposed Date | Ngày thanh lý tài sản. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tài sản | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Disposed Date | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Disposed Date: mặc định fields.Date.today

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Dispose | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Dispose
- Kích hoạt: nút Dispose trên cửa sổ Dispose
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Số lượng tài sản chọn phải bằng 1. Thiếu thì hệ thống báo "You may only dispose one asset at a time"
  - Ngày thanh lý không được trước ngày kế toán đầu tiên. Thiếu thì hệ thống báo "The disposed date cannot be set before the first accounting date!"
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng tài sản được chọn trong ngữ cảnh hiện tại.
  2. Hệ thống xác định ngày kế toán đầu tiên của tài sản dựa trên cấu hình ngày kế toán.
  3. Hệ thống kiểm tra ngày thanh lý so với ngày kế toán đầu tiên.
  4. Hệ thống gọi quy trình thanh lý tài sản với ngày thanh lý và trạng thái thanh lý được cập nhật.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Dispose | "You may only dispose one asset at a time" | [?] |
| Bấm nút Dispose | "The disposed date cannot be set before the first accounting date!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tài sản | - | Không sửa tay |

Thêm và xóa
Chưa xác định [?]

Xóa chứng từ
Chưa xác định [?]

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý tài sản có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến xử lý tài sản.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền của Odoo 17: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong khi các quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Vì mẫu dữ liệu không có trường Công ty và không có quy tắc lọc theo Công ty, dữ liệu không bị giới hạn theo đơn vị kinh doanh. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền.

Vai trò Quản lý tài sản có quyền thực hiện các thao tác trên tài sản [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/asset_dispose_wizard.md](../../_tech/ke_toan_tai_chinh/asset_dispose_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
