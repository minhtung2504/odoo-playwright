---
title: Giá trị thực hiện (Trước VAT)
linh_vuc: Dự án & Thi công
loai: chung_tu
model: executed.value.before.vat
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Giá trị thực hiện (Trước VAT)

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Giá trị thực hiện (Trước VAT)
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới giá trị thực hiện, nhập thông tin trước thuế, lưu và xác nhận dữ liệu
- [Trường và công thức chính](#công-thức-tính): Giá trị thực hiện luỹ kế bằng Giá trị thực hiện đến kỳ trước cộng Giá trị thực hiện đợt này
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Giá trị thực hiện (Trước VAT): Ai có quyền thực hiện các thao tác trên chứng từ này?
Cách hỏi khác: Phân quyền cho chứng từ này; Ai được phép xem và sửa dữ liệu
Người dùng thuộc nhóm người dùng cơ bản có quyền xem, tạo, sửa và xóa dữ liệu của mẫu dữ liệu này. Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.

Các danh mục cần khai báo trước:
* Phiếu giá IPC
* Tiền tệ
* Công ty

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Tạo mới giá trị thực hiện.
2. Nhập thông tin trước thuế.
3. Lưu và xác nhận dữ liệu.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Giá trị thực hiện (Trước VAT) không chứa thông tin về các nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể, các nội dung sau đây chưa xác định [?].

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin tại các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ Giá trị thực hiện (Trước VAT).

### Xác nhận
1. Chọn chứng từ cần xác nhận.
2. Nhấn nút chưa xác định [?].
Kết quả: Chứng từ được chuyển sang trạng thái đã xác nhận.

### Hủy
1. Chọn chứng từ cần hủy.
2. Nhấn nút chưa xác định [?].
Kết quả: Chứng từ bị hủy.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản thực hiện giá trị thực hiện đợt này

Người dùng tạo mới giá trị thực hiện và nhập thông tin trước thuế. Hệ thống tự động tính toán và hiển thị các giá trị sau:

- Giá trị thực hiện đến kỳ trước: 100.000.000 (số liệu minh họa)
- Giá trị thực hiện đợt này: 50.000.000 (số liệu minh họa)
- Giá trị thực hiện luỹ kế: 150.000.000 (số liệu minh họa)

Hệ thống tính toán dựa trên công thức: Giá trị thực hiện luỹ kế = Giá trị thực hiện đến kỳ trước + Giá trị thực hiện đợt này.

Sau khi lưu và xác nhận dữ liệu, hệ thống sinh chứng từ giá trị thực hiện.

Bút toán kế toán được ghi nhận như sau:
- Nợ: Tài khoản lấy từ trường cấu hình tương ứng.
- Có: Tài khoản lấy từ trường cấu lịp tương ứng.

Chưa xác định [?] các tài khoản cụ thể và các bước phát sinh sau khi xác nhận.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Phân loại | Classification | Phân loại loại hình giao dịch. | Tùy chỉnh Xboss |
| Phiếu giá IPC | IPC | Chọn Phiếu giá IPC. | Tùy chỉnh Xboss |
| Giá trị thực hiện đến kỳ trước | Previous Executed Value | Giá trị thực hiện đến kỳ trước. | Tùy chỉnh Xboss |
| Giá trị thực hiện đợt này | Current Executed Value | Giá trị thực hiện đợt này. | Tùy chỉnh Xboss |
| Giá trị thực hiện luỹ kế | Cumulative Executed Value | Giá trị thực hiện luỹ kế. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company Id | content | Tùy chỉnh Xboss |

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

Giá trị thực hiện luỹ kế được tính dựa trên tổng giá trị của các kỳ trước và giá trị của kỳ hiện tại.

Số liệu minh họa:
- Giá trị thực hiện đến kỳ trước: 100.000.000
- Giá trị thực hiện đợt này: 50.000.000
- Giá trị thực hiện luỹ kế: 150.000.000

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Giá trị thực hiện (Trước VAT) | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Việc thêm hoặc xóa chứng từ chưa xác định [?].
Việc xóa chứng từ chưa xác định [?].

> **Lưu ý:** Các thông tin về quyền chỉnh sửa và xóa chứng từ chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị. Người dùng thuộc nhóm người dùng cơ bản có quyền xem, tạo, sửa và xóa dữ liệu của mẫu dữ liệu này. Các quyền hạn khác cho các vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-064 | Trường Phân loại không xuất hiện trên bất kỳ giao diện nào. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Phân loại. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_before_vat.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được triển khai trên giao diện. |
| HT-DA-065 | Trường IPC không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_before_vat.md#trường) | Giữ nguyên. |
| HT-DA-066 | Trường Giá trị thực hiện trước đó không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_before_vat.md#trường) | Giữ nguyên. |
| HT-DA-067 | Trường Giá trị thực hiện hiện tại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_before_vat.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/executed_value_before_vat.md](../../_tech/du_an_thi_cong/executed_value_before_vat.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
