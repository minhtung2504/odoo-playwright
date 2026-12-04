---
title: Giá trị thực hiện (Sau VAT)
linh_vuc: Dự án & Thi công
loai: chung_tu
model: executed.value.after.vat
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Giá trị thực hiện (Sau VAT)

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Giá trị thực hiện (Sau VAT) dùng để ghi nhận giá trị thực hiện.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới giá trị thực hiện rồi nhập thông tin cần thiết và lưu xác nhận.
- [Trường và công thức chính](#công-thức-tính): Giá trị thực hiện luỹ kế bằng Giá trị thực hiện đến kỳ trước cộng Giá trị thực hiện đợt này.
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Giá trị thực hiện (Sau VAT): Làm thế nào để tạo mới chứng từ?
Cách hỏi khác: -
Người dùng thực hiện các bước: Tạo mới giá trị thực hiện, Nhập các thông tin cần thiết cho giá trị thực hiện, Lưu và xác nhận giá trị thực hiện.
Xem mục Quy trình.

#### Giá trị thực hiện (Sau VAT): Ai có quyền thực hiện các thao tác trên mẫu dữ liệu này?
Cách hỏi khác: -
Người dùng thuộc nhóm người dùng nội bộ có quyền xem, tạo, sửa và xóa dữ liệu trên mẫu Giá trị thực hiện sau thuế.
Xem mục Phân quyền.

#### Giá trị thực hiện (Sau VAT): Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Giá trị thực hiện (Sau VAT): Làm thế nào để xóa chứng từ?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Giá trị thực hiện (Sau VAT): Tại sao không thể thực hiện một số thao tác?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Giá trị thực hiện (Sau VAT): Ai có quyền thực hiện các thao tác trên mẫu Giá trị thực hiện sau thuế?
Cách hỏi khác: Ai được quyền sửa xóa dữ liệu này?; Phân quyền cho mẫu này thế nào?
Người dùng thuộc nhóm người dùng nội bộ có quyền xem, tạo, sửa và xóa dữ liệu trên mẫu Giá trị thực hiện sau thuế.
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước:
* Phiếu giá IPC
* Tiền tệ
* Công ty
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Giá trị thực hiện (Sau VAT) không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới giá trị thực hiện.
2. Nhập các thông tin cần thiết cho giá trị thực hiện.
3. Lưu và xác nhận giá trị thực hiện.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp không chứa thông tin về các nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể cho chứng từ Giá trị thực hiện (Sau VAT), các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Người dùng tạo mới giá trị thực hiện để ghi nhận khoản thanh toán hoặc thực hiện của khách hàng.

1. Người dùng nhập các thông tin cần thiết cho giá trị thực hiện.
2. Người dùng nhấn Lưu và xác nhận.
3. Hệ thống tự động tính toán trường Giá trị thực hiện luỹ kế dựa trên công thức: Giá trị thực hiện luỹ kế = Giá trị thực hiện đến kỳ trước + Giá trị thực hiện đợt này.

Ví dụ minh họa:
*   Giá trị thực hiện đến kỳ trước: 100.000.000
*   Giá trị thực hiện đợt này: 50.000.000
*   Giá trị thực hiện luỹ kế: 150.000.000

Hệ thống sinh chứng từ giá trị thực hiện sau khi xác nhận.

Bút toán kế toán:
*   Nợ: Tài khoản lấy từ trường cấu hình.
*   Có: Tài khoản lấy từ trường cấu hình.

[?] Chưa xác định các trường thông tin cần thiết và loại chứng từ cụ thể được sinh ra.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Phân loại | Classification | Phân loại loại hình giao dịch. | Tùy chỉnh Xboss |
| Phiếu giá IPC | IPC | Liên kết với Phiếu giá IPC. | Tùy chỉnh Xboss |
| Giá trị thực hiện đến kỳ trước | Previous Executed Value | Giá trị thực hiện đến kỳ trước. | Tùy chỉnh Xboss |
| Giá trị thực hiện đợt này | Current Executed Value | Giá trị thực hiện đợt này. | Tùy chỉnh Xboss |
| Giá trị thực hiện luỹ kế | Cumulative Executed Value | Giá trị thực hiện luỹ kế. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn đơn vị tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Phân loại | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu giá IPC | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị thực hiện đến kỳ trước | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị thực hiện đợt này | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị thực hiện luỹ kế | Tự tính | tự tính từ Giá trị thực hiện đến kỳ trước, Giá trị thực hiện đợt này | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Phiếu giá IPC | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Phiếu giá IPC | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Phân loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Trong Kế hoạch | Nằm trong kế hoạch |
| Không trong kế hoạch | Không nằm trong kế hoạch |

## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Giá trị thực hiện luỹ kế

Công thức tính: Giá trị thực hiện luỹ kế = Giá trị thực hiện đến kỳ trước + Giá trị thực hiện đợt này.

Hệ thống thực hiện tính toán dựa trên tổng giá trị của hai trường trên.

Ví dụ minh họa:
*   Giá trị thực hiện đến kỳ trước: 100.000.000
*   Giá trị thực hiện đợt này: 50.000.000
*   Giá trị thực hiện luỹ kế: 150.000.000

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

Chi tiết điều kiện

*   Thêm mới: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng nội bộ có quyền xem, tạo, sửa và xóa dữ liệu trên mẫu Giá trị thực hiện sau thuế [Code].

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và các quy tắc lọc. Trong trường hợp đa công ty, mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò người dùng nội bộ có quyền thực hiện các thao tác trên mẫu Giá trị thực hiện sau thuế [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-060 | Trường Phân loại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_after_vat.md#trường) | Giữ nguyên. |
| HT-DA-061 | Trường IPC không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_after_vat.md#trường) | Giữ nguyên. |
| HT-DA-062 | Trường Giá trị thực hiện trước đó không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_after_vat.md#trường) | Giữ nguyên. |
| HT-DA-063 | Trường Giá trị thực hiện hiện tại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_after_vat.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/executed_value_after_vat.md](../../_tech/du_an_thi_cong/executed_value_after_vat.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
