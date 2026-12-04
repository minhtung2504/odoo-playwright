---
title: Quy tắc bảng giá
linh_vuc: -
loai: chung_tu
model: product.pricelist.item
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Quy tắc bảng giá

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quy tắc bảng giá là chức năng thiết lập quy tắc để hệ thống tự động tính toán giá dựa trên các tiêu chí đã thiết lập.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng truy cập menu tương ứng để tạo mới quy tắc bảng giá và nhập thông tin vào các trường bắt buộc.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống kiểm tra vòng lặp gán bảng giá chính làm bảng giá khác, kiểm tra khoảng ngày và biên độ.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Quy tắc bảng giá: Tại sao không thể gán Bảng giá chính làm Bảng giá khác?
Cách hỏi khác: -
Tại sao không gán được Bảng giá chính; Lỗi gán Bảng giá chính
Hệ thống không cho phép gán Bảng giá chính làm Bảng giá khác trong Mục bảng giá. Xem mục Quy tắc chặn.

#### Quy tắc bảng giá: Tại sao hệ thống báo lỗi ngày kết thúc không lớn hơn ngày bắt đầu?
Cách hỏi khác: -
Lỗi ngày kết thúc; Ngày kết thúc không hợp lệ
Hệ thống kiểm tra và yêu cầu ngày kết thúc phải lớn hơn ngày bắt đầu. Xem mục Quy tắc chặn.

#### Quy tắc bảng giá: Tại sao hệ thống báo lỗi biên độ tối thiểu phải thấp hơn biên độ tối đa?
Cách hỏi khác: -
Lỗi biên độ; Biên độ không hợp lệ
Hệ thống yêu cầu biên độ tối thiểu phải thấp hơn biên độ tối đa. Xem mục Quy tắc chặn.

#### Quy tắc bảng giá: Tại sao hệ thống yêu cầu chỉ định danh mục, sản phẩm hoặc biến thể sản phẩm?
Cách hỏi khác: -
Tại sao phải chỉ định danh mục; Thiếu thông tin sản phẩm
Hệ thống yêu cầu chỉ định danh mục, sản phẩm hoặc biến thể sản phẩm tùy theo quy tắc áp dụng. Xem mục Quy tắc chặn.

#### Quy tắc bảng giá: Khi chọn Áp dụng cho toàn cầu, hệ thống thay đổi những gì?
Cách hỏi khác: -
Chọn Áp dụng cho toàn cầu thì sao; Thay đổi khi chọn toàn cầu
Hệ thống tự động xóa giá trị của Sản phẩm, Mẫu sản phẩm và Danh mục. Xem mục Sửa và xóa theo trạng thái.

#### Quy tắc bảng giá: Khi chọn Áp dụng cho Danh mục sản phẩm, hệ thống thay đổi những gì?
Cách hỏi khác: -
Chọn cho Danh mục sản phẩm thì sao; Thay đổi khi chọn Danh mục
Hệ thống tự động xóa giá trị của Sản phẩm và Mẫu sản phẩm. Xem mục Sửa và xóa theo trạng thái.

#### Quy tắc bảng giá: Khi chọn Áp dụng cho Sản phẩm, hệ thống thay đổi những gì?
Cách hỏi khác: -
Chọn cho Sản phẩm thì sao; Thay đổi khi chọn Sản phẩm
Hệ thống tự động xóa giá trị của Danh mục. Xem mục Sửa và xóa theo trạng thái.

#### Quy tắc bảng giá: Khi chọn Áp dụng cho Biến thể sản phẩm, hệ thống thay đổi những gì?
Cách hỏi khác: -
Chọn cho Biến thể sản phẩm thì sao; Thay đổi khi chọn Biến thể
Hệ thống tự động xóa giá trị của Danh mục. Xem mục Sửa và xóa theo trạng thái.

#### Quy tắc bảng giá: Khi thay đổi loại tính toán giá thì hệ thống cập nhật gì?
Cách hỏi khác: Đổi tính toán giá thì hệ thống điền gì?; Thay đổi tính toán giá có tự động điền gì không?
Khi đổi Tính toán giá, hệ thống tự điền Giá cố định và Giá phần trăm. Xem mục Giá trị tự động điền.

#### Quy tắc bảng giá: Khi chọn Biến thể sản phẩm hệ thống tự điền trường nào?
Cách hỏi khác: Chọn Biến thể sản phẩm thì hệ thống điền gì?; Đổi Biến thể sản phẩm có tự điền gì không?
Khi đổi Biến thể sản phẩm, hệ thống tự điền Sản phẩm. Xem mục Giá trị tự động điền.

#### Quy tắc bảng giá: Khi chọn Sản phẩm hệ thống tự điền trường nào?
Cách hỏi khác: Chọn Sản phẩm thì hệ thống điền gì?; Đổi Sản phẩm có tự điền gì không?
Khi đổi Sản phẩm, hệ thống tự điền Biến thể sản phẩm. Xem mục Giá trị tự động điền.

#### Quy tắc bảng giá: Ai có quyền tạo và xóa quy tắc bảng giá?
Cách hỏi khác: Ai được quyền quản lý dữ liệu sản phẩm?; Quyền hạn của nhóm Quản lý bán hàng là gì?
Nhóm Quản lý bán hàng có quyền đọc, ghi, tạo và xóa các mục dữ liệu sản phẩm. Người dùng thuộc nhóm Quản trị hệ thống có quyền đầy đủ trên các mục dữ liệu sản phẩm. Xem mục Phân quyền.

#### Quy tắc bảng giá: Hệ thống kiểm tra điều kiện gì khi lưu quy tắc?
Cách hỏi khác: Có quy tắc nào khi lưu không?; Kiểm tra điều kiện gì khi lưu?
Hệ thống kiểm tra vòng lặp (không được gán Bảng giá chính làm Bảng giá khác), kiểm tra khoảng ngày (Ngày kết thúc phải lớn hơn ngày bắt đầu), kiểm tra biên độ (Biên độ tối thiểu phải thấp hơn biên độ tối đa) và kiểm tra tính nhất quán của sản phẩm. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mở chứng từ tại: Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước:
*   Bảng giá
*   Công ty
*   Tiền tệ
*   Danh mục sản phẩm
*   Sản phẩm
*   Biến thể sản phẩm
*   Bảng giá khác

Cách cấp số chứng từ: không có.

## Quy trình

Quy tắc bảng giá không có trường trạng thái.

Các bước chính của chức năng:
1. Thiết lập quy tắc bảng giá.
2. Áp dụng quy tắc vào sản phẩm hoặc dịch vụ.
3. Hệ thống tự động tính toán giá dựa trên quy tắc đã thiết lập.

## Hướng dẫn thao tác

1. Truy cập vào menu tương ứng để tạo mới quy tắc bảng giá.
2. Nhập thông tin vào các trường bắt buộc:
    - Bảng giá: Chọn bảng giá cần thiết.
    - Áp dụng cho: Chọn đối tượng áp dụng.
    - Dựa trên: Chọn tiêu chí dựa trên.
    - Tính toán giá: Nhập công thức hoặc giá trị tính toán.
3. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống tạo mới quy tắc bảng giá với các thông tin đã nhập.

> **Lưu ý:** Các trường Bảng giá, Áp dụng cho, Dựa trên, Tính toán giá và Áp dụng cho là bắt buộc.

Chưa xác định [?] các nút và số chứng từ liên quan đến quy trình này.

## Kịch bản minh họa

Quy trình bắt đầu từ việc thiết lập quy tắc bảng giá và gán vào sản phẩm để hệ thống tự động tính toán giá.

Bước 1: Thiết lập quy tắc bảng giá
Người dùng tạo quy tắc bảng giá mới. Hệ thống cho phép thiết lập các điều kiện và giá trị tương ứng.

Bước 2: Áp dụng quy tắc vào sản phẩm
Người dùng chọn sản phẩm và gán quy tắc bảng giá đã thiết lập vào sản phẩm đó.

Bước 3: Hệ thống tự động tính toán
Khi sản phẩm có quy tắc bảng giá, hệ thống tự động tính toán giá dựa trên quy tắc đã thiết lập.

Kết quả và bút toán
Hệ thống tự động tính toán giá dựa trên quy tắc đã thiết lập [Code].
Chứng từ được sinh ra từ quy trình này chưa xác định [?].
Bút toán Nợ/Có của quy trình này chưa xác định [?].

Số liệu minh họa
- Sản phẩm: Sản phẩm A
- Quy tắc: Giảm giá 10% cho đơn hàng trên 100 đơn vị
- Giá gốc: 100.000
- Giá sau quy tắc: 90.000

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (24 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Bảng giá | Pricelist | Chọn bảng giá áp dụng cho quy tắc này. | Chuẩn Odoo |
| Công ty | Company Id | Chọn công ty quản lý quy tắc. | Chuẩn Odoo |
| Tiền tệ | Currency Id | Chọn loại tiền tệ sử dụng. | Chuẩn Odoo |
| Ngày bắt đầu | Start Date | Ngày bắt đầu hiệu lực của quy tắc. | Chuẩn Odoo |
| Ngày kết thúc | End Date | Ngày kết thúc hiệu lực của quy tắc. | Chuẩn Odoo |
| Số lượng tối thiểu | Min. Quantity | Số lượng tối thiểu để áp dụng quy tắc. | Chuẩn Odoo |
| Áp dụng cho | Apply On | Chọn loại sản phẩm áp dụng cho quy tắc. | Chuẩn Odoo |
| Danh mục sản phẩm | Product Category | Chọn danh mục sản phẩm áp dụng. | Chuẩn Odoo |
| Sản phẩm | Product | Chọn mẫu sản phẩm áp dụng. | Chuẩn Odoo |
| Biến thể sản phẩm | Product Variant | Chọn biến thể sản phẩm áp dụng. | Chuẩn Odoo |
| Dựa trên | Based on | Chọn loại giá cơ sở để tính toán. | Chuẩn Odoo |
| Bảng giá khác | Other Pricelist | Chọn bảng giá khác làm cơ sở tính toán. | Chuẩn Odoo |
| Tính toán giá | Compute Price | Chọn phương thức tính toán giá. | Chuẩn Odoo |
| Giá cố định | Fixed Price | Giá cố định cho sản phẩm. | Chuẩn Odoo |
| Giá phần trăm | Percentage Price | Giá phần trăm cho sản phẩm. | Chuẩn Odoo |
| Chiết khấu | Price Discount | Chiết khấu cho sản phẩm. | Chuẩn Odoo |
| Làm tròn giá | Price Rounding | Sets the price so that it is a multiple of this value. Rounding is applied after the discount and before the surcharge. To have prices that end in 9.99, set rounding 10, surcharge -0.01 | Chuẩn Odoo |
| Phụ thu | Price Surcharge | Số tiền phụ thu hoặc cộng thêm. | Chuẩn Odoo |
| Biên lợi nhuận tối thiểu | Min. Price Margin | Biên lợi nhuận tối thiểu trên giá cơ sở. | Chuẩn Odoo |
| Biên lợi nhuận tối đa | Max. Price Margin | Biên lợi nhuận tối đa trên giá cơ sở. | Chuẩn Odoo |
| Tên | Name | Tên quy tắc cho dòng sản phẩm. | Chuẩn Odoo |
| Giá | Price | Giá hiển thị cho dòng sản phẩm. | Chuẩn Odoo |
| Mẹo quy tắc | Rule Tip | Mẹo hướng dẫn cho quy tắc. | Chuẩn Odoo |
| Áp dụng cho | Applied For | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Bảng giá | Người dùng nhập | mặc định _default_pricelist_id | Luôn bắt buộc | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Bảng giá | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Bảng giá | - | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng tối thiểu | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Áp dụng cho | Người dùng nhập | mặc định Tất cả sản phẩm; gán thêm khi lưu mới | Luôn bắt buộc | Luôn sửa được |
| Danh mục sản phẩm | Người dùng nhập | - | Khi Áp dụng cho là Danh mục sản phẩm | Luôn sửa được |
| Sản phẩm | Người dùng nhập | điền khi đổi Biến thể sản phẩm | Khi Áp dụng cho là Sản phẩm | Luôn sửa được |
| Biến thể sản phẩm | Người dùng nhập | điền khi đổi Sản phẩm | Khi Áp dụng cho là Biến thể sản phẩm | Khóa khi theo điều kiện trên màn hình |
| Dựa trên | Người dùng nhập | mặc định Giá bán | Luôn bắt buộc | Luôn sửa được |
| Bảng giá khác | Người dùng nhập | - | Khi Tính toán giá là Công thức và Dựa trên là Bảng giá khác | Khóa khi Dựa trên khác Bảng giá khác |
| Tính toán giá | Người dùng nhập | mặc định Giá cố định | Luôn bắt buộc | Luôn sửa được |
| Giá cố định | Người dùng nhập | điền khi đổi Tính toán giá | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Giá phần trăm | Người dùng nhập | điền khi đổi Tính toán giá | - | Luôn sửa được |
| Chiết khấu | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Làm tròn giá | Người dùng nhập | - | - | Luôn sửa được |
| Phụ thu | Người dùng nhập | - | - | Luôn sửa được |
| Biên lợi nhuận tối thiểu | Người dùng nhập | - | - | Luôn sửa được |
| Biên lợi nhuận tối đa | Người dùng nhập | - | - | Luôn sửa được |
| Tên | Tự tính | tự tính từ Áp dụng cho, Danh mục sản phẩm, Sản phẩm, Biến thể sản phẩm | - | Luôn sửa được |
| Giá | Tự tính | tự tính từ Áp dụng cho, Danh mục sản phẩm, Sản phẩm, Biến thể sản phẩm | - | Luôn sửa được |
| Mẹo quy tắc | Tự tính | tự tính từ Lang, Tính toán giá, Chiết khấu, Phụ thu | - | Luôn sửa được |
| Áp dụng cho | Người dùng nhập | mặc định Tất cả | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Áp dụng cho:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tất cả sản phẩm | - |
| Danh mục sản phẩm | - |
| Sản phẩm | - |
| Biến thể sản phẩm | - |

Giá trị của Dựa trên:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giá bán | Dựa trên giá bán |
| Chi phí | Dựa trên chi phí |
| Bảng giá khác | - |

Giá trị của Tính toán giá:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giá cố định | Giá cố định |
| Chiết khấu | Chiết khấu |
| Công thức | Công thức |

Giá trị của Áp dụng cho:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tất cả | Áp dụng cho tất cả sản phẩm |
| Giá bán | Áp dụng cho giá bán |
| Giá định kỳ | Áp dụng cho giá định kỳ |

## Giá trị tự động điền

Lúc tạo mới:
- Bảng giá: mặc định _default_pricelist_id
- Số lượng tối thiểu: mặc định 0
- Áp dụng cho: mặc định Tất cả sản phẩm; gán thêm khi lưu mới
- Dựa trên: mặc định Giá bán
- Tính toán giá: mặc định Giá cố định
- Chiết khấu: mặc định 0
- Áp dụng cho: mặc định Tất cả

Khi chọn hoặc đổi trường trên form:
- Khi đổi Tính toán giá: hệ thống điền Giá cố định, Giá phần trăm
- Khi đổi Biến thể sản phẩm: hệ thống điền Sản phẩm
- Khi đổi Sản phẩm: hệ thống điền Biến thể sản phẩm

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Áp dụng cho (gán thêm khi lưu mới)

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
| Lưu thay đổi Sản phẩm | "You cannot create price list rule for %s. Because this product is not recurring product" | [?] |
| Lưu thay đổi Bảng giá khác, Bảng giá, Dựa trên | "You cannot assign the Main Pricelist as Other Pricelist in PriceList Item" | [?] |
| Lưu thay đổi Ngày bắt đầu, Ngày kết thúc | "%s: end date (%s) should be greater than start date (%s)" | [?] |
| Lưu thay đổi Biên lợi nhuận tối thiểu, Biên lợi nhuận tối đa | "The minimum margin should be lower than the maximum margin." | [?] |
| Lưu thay đổi Biến thể sản phẩm, Sản phẩm, Danh mục sản phẩm | "Please specify the category for which this rule should be applied" | [?] |
| Lưu thay đổi Biến thể sản phẩm, Sản phẩm, Danh mục sản phẩm | "Please specify the product for which this rule should be applied" | [?] |
| Lưu thay đổi Biến thể sản phẩm, Sản phẩm, Danh mục sản phẩm | "Please specify the product variant for which this rule should be applied" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Biến thể sản phẩm | Khóa khi theo điều kiện trên màn hình [?] |
| Bảng giá khác | Khóa khi Dựa trên khác Bảng giá khác [?] |

Thêm và xóa
Hệ thống kiểm tra các điều kiện sau khi thực hiện thao tác:
* Kiểm tra vòng lặp: Không được gán Bảng giá chính làm Bảng giá khác trong Mục bảng giá.
* Kiểm tra khoảng ngày: Ngày kết thúc phải lớn hơn ngày bắt đầu.
* Kiểm tra biên độ: Biên độ tối thiểu phải thấp hơn biên độ tối đa.
* Kiểm tra tính nhất quán của sản phẩm: Yêu cầu chỉ định danh mục, sản phẩm hoặc biến thể sản phẩm tùy theo quy tắc áp dụng.
* Kiểm tra mẫu sản phẩm: Không thể tạo quy tắc bảng giá cho sản phẩm vì sản phẩm này không phải là sản phẩm định kỳ.

Xóa chứng từ
Chưa xác định [?].

Cập nhật dữ liệu
Khi cập nhật trường Áp dụng cho, hệ thống tự động điều chỉnh các trường liên quan để đảm bảo tính nhất quán cho việc tìm kiếm:
* Nếu chọn Áp dụng cho toàn cầu: Hệ thống xóa giá trị của Sản phẩm, Mẫu sản phẩm và Danh mục.
* Nếu chọn Áp dụng cho Danh mục sản phẩm: Hệ thống xóa giá trị của Sản phẩm và Mẫu sản phẩm.
* Nếu chọn Áp dụng cho Sản phẩm: Hệ thống xóa giá trị của Danh mục.
* Nếu chọn Áp dụng cho Biến thể sản phẩm: Hệ thống xóa giá trị của Danh mục.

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
| user | có | - | - | - |
| Settings | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị hệ thống có quyền đầy đủ trên các mục dữ liệu sản phẩm. Nhóm Quản lý bán hàng có quyền đọc, ghi, tạo và xóa các mục dữ liệu sản phẩm. Người dùng thông thường chỉ có quyền đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Hệ thống kiểm tra quyền truy cập mẫu dữ liệu thông qua các nhóm quyền; người dùng cần thuộc một trong các nhóm có quyền tương ứng. Đối với dữ liệu đa công ty, hệ thống sử dụng trường Công ty để lọc bản ghi. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm quyền của người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết.

Vai trò Quản trị hệ thống có quyền thực hiện các thao tác quản trị [?].
Vai trò Quản lý bán hàng có quyền quản lý bán hàng [?].
Vai trò Người dùng thông thường có quyền xem cơ bản [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/SCM/product_pricelist_item.md](../../_tech/SCM/product_pricelist_item.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
