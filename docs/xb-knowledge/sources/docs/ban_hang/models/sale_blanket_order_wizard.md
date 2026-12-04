---
title: sale.blanket.order.wizard
linh_vuc: Bán hàng
loai: wizard
model: sale.blanket.order.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# sale.blanket.order.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhấn nút Create and View Order để bắt đầu quy trình
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Create and View Order trên đơn hàng khung
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi danh sách dòng đơn hàng trống hoặc khác loại tiền tệ hoặc vượt quá số lượng còn lại
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tự động tạo đơn bán từ các dòng hàng có số lượng khác 0

## Hỏi đáp nhanh

#### sale.blanket.order.wizard: Đơn hàng khung: Nút Create and View Order có tác dụng gì?
Cách hỏi khác: Nút tạo đơn hàng; chức năng nút Create and View Order
Nút này dùng để tạo đơn hàng bán mới từ các dòng hàng có số lượng lớn hơn 0 trong đơn hàng khung. Hệ thống sẽ kiểm tra tính nhất quán của tiền tệ, danh mục hàng hóa, người dùng, điều khoản thanh toán, mã tham chiếu khách hàng và thẻ trước khi tạo. Xem mục Nút bấm và chức năng.

#### sale.blanket.order.wizard: Đơn hàng khung: Hệ thống lấy thông tin nào từ dòng đơn hàng để tạo đơn bán?
Cách hỏi khác: Thông tin lấy từ dòng đơn hàng; dữ liệu tự động lấy
Hệ thống tự động lấy khách hàng, người dùng, loại tiền tệ, danh mục hàng hóa, điều khoản thanh toán, mã tham chiếu khách hàng và thẻ từ dòng đơn hàng. Tài khoản phân tích được lấy từ đơn hàng khung. Xem mục Nút bấm và chức năng.

#### sale.blanket.order.wizard: Đơn hàng khung: Đơn hàng bán mới được tạo ra ở trạng thái nào?
Cách hỏi khác: Trạng thái đơn hàng mới; đơn hàng tạo ra ở trạng thái nào
Đơn hàng bán được tạo ở trạng thái chưa gửi. Xem mục Nút bấm và chức năng.

#### sale.blanket.order.wizard: Đơn hàng khung: Làm thế nào để hệ thống gán dự án cho đơn hàng bán?
Cách hỏi khác: Cách gán dự án; đơn hàng không có dự án
Hệ thống tự động kiểm tra và gán dự án cho đơn hàng nếu đơn hàng khung không có dự án nhưng các dòng đơn hàng thuộc dự án. Xem mục Nút bấm và chức năng.

#### sale.blanket.order.wizard: Đơn hàng khung: Có thể sửa ID đơn hàng khung không?
Cách hỏi khác: Sửa ID đơn hàng khung; chỉnh sửa Blanket Order Id
Trường Blanket Order Id không cho phép sửa tay. Xem mục Sửa và xóa theo trạng thái.

#### sale.blanket.order.wizard: Khi tạo đơn bán từ đơn hàng khung, các thông tin nào được tự động lấy từ dòng đơn hàng?
Cách hỏi khác: Thông tin nào tự động lấy từ dòng đơn hàng; Các trường tự điền từ dòng đơn hàng?
Hệ thống tự lấy khách hàng, người dùng, loại tiền tệ, danh mục hàng hóa, điều khoản thanh toán, mã tham chiếu khách hàng và thẻ từ dòng đơn hàng. Tài khoản phân tích lấy từ tài khoản phân tích của đơn hàng khung. Dự án lấy từ dự án của đơn hàng khung hoặc dự án của đơn hàng của dòng đơn hàng. Xem mục Nút bấm và chức năng.

#### sale.blanket.order.wizard: Hệ thống xử lý như thế nào khi tạo đơn hàng bán từ đơn hàng khung?
Cách hỏi khác: Quy trình tạo đơn hàng bán từ đơn hàng khung; Các bước tạo đơn bán?
Hệ thống lọc các dòng có số lượng lớn hơn 0 và kiểm tra tính nhất quán của loại tiền tệ, danh mục hàng hóa, người dùng, điều khoản thanh toán, mã tham chiếu khách hàng và thẻ. Hệ thống chuẩn bị dữ liệu cho các dòng đơn hàng và đơn hàng, sau đó kiểm tra và gán dự án nếu cần. Cuối cùng hệ thống tạo đơn hàng bán mới ở trạng thái chưa gửi. Xem mục Nút bấm và chức năng.

#### sale.blanket.order.wizard: Ai có quyền thực hiện các thao tác trên đơn hàng khung?
Cách hỏi khác: Ai được quyền tạo đơn hàng khung; Phân quyền đơn hàng khung?
Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi trong mẫu đơn hàng khung. Vai trò của người dùng trong các tác vụ cụ thể chưa xác định [?]. Xem mục Phân quyền.

#### sale.blanket.order.wizard: Đơn hàng khung có thể chỉnh sửa hoặc xóa ở trạng thái nào?
Cách hỏi khác: Sửa đơn hàng khung khi nào; Xóa đơn hàng khung lúc nào?
Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu. Chưa xác định [?] chứng từ được xóa ở trạng thái nào. Xem mục Sửa và xóa theo trạng thái.

#### sale.blanket.order.wizard: Hệ thống báo lỗi gì khi số lượng đặt hàng lớn hơn số lượng còn lại?
Cách hỏi khác: Lỗi khi đặt hàng quá số lượng còn lại; Báo lỗi gì khi vượt quá số lượng?
Hệ thống báo "You can't order more than the remaining quantities" và không cho phép tạo đơn. Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

không có.
không có.
không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
1. Nhấn nút Create and View Order để bắt đầu quy trình.
2. Hệ thống thực hiện các bước xử lý tiếp theo sau khi nhấn nút.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Create and View Order** | - | - |

> **Lưu ý:** Các bước xử lý sau khi nhấn nút **Create and View Order** chưa xác định [?].

## Hướng dẫn thao tác

1. Nhấn nút Create and View Order.
2. Hệ thống hiển thị giao diện đơn hàng.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Tạo đơn bán từ đơn hàng khung

Kịch bản này mô tả việc tạo đơn bán từ các dòng hàng có số lượng đặt hàng lớn hơn 0 trên đơn hàng khung.

Các bước thực hiện:
1. Người dùng nhấn nút Create and View Order trên đơn hàng khung.
2. Hệ thống lọc các dòng có số lượng lớn hơn 0.
3. Hệ thống kiểm tra tính nhất quán của các thông tin sau từ các dòng đơn hàng: loại tiền tệ, danh mục hàng hóa, người dùng, điều khoản thanh toán, mã tham chiếu khách hàng và thẻ.
4. Hệ thống chuẩn bị dữ liệu cho các dòng đơn hàng bao gồm: phân bổ phân tích, sản phẩm, tên sản phẩm, đơn vị tính, số thứ tự, đơn giá, dòng đơn hàng khung, số lượng sản phẩm, mã thuế và các thông tin bổ sung như nhà sản xuất hoặc đơn vị tính phụ.
5. Hệ thống chuẩn bị dữ liệu cho đơn hàng bao gồm: khách hàng, nguồn gốc, người dùng, loại tiền tệ, danh mục hàng hóa, điều khoản thanh toán, danh sách dòng đơn hàng, tài khoản phân tích, mã tham chiếu khách hàng và thẻ.
6. Hệ thống kiểm tra và gán dự án cho đơn hàng nếu đơn hàng khung không có dự án nhưng các dòng đơn hàng thuộc dự án.
7. Hệ thống sinh đơn hàng bán mới ở trạng thái chưa gửi.

Số liệu minh họa:
- Khách hàng: Khách hàng A
- Loại tiền tệ: VND
- Danh mục hàng hóa: Thiết bị điện tử
- Điều khoản thanh toán: Thanh toán ngay
- Mã tham chiếu khách hàng: REF001
- Tài khoản phân tích: Lấy từ trường Tài khoản phân tích trên đơn hàng khung
- Dự án: Lấy từ dự án của đơn hàng khung hoặc dự án của đơn hàng của dòng đơn hàng
- Số lượng đặt hàng: 10
- Số lượng còn lại: 20

Kết quả:
- Đơn hàng bán được tạo với các thông tin được đồng nhất từ đơn hàng khung.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Chưa xác định [?] các bút toán kế toán, phiếu kho, dự án hoặc lương phát sinh từ hành động này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Blanket Order Id | Blanket Order Id | Liên kết với Hợp đồng nguyên tắc. | Tùy chỉnh Xboss |
| Đơn mua hàng (viết tắt: đơn mua) | Purchase Order | Liên kết với Đơn bán. | Tùy chỉnh Xboss |
| Lines | Lines | Danh sách các dòng sản phẩm. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Blanket Order Id | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Đơn mua hàng (viết tắt: đơn mua) | Người dùng nhập | - | - | Luôn sửa được |
| Lines | Người dùng nhập | mặc định _default_lines | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Blanket Order Id: mặc định tính lúc tạo mới [Code]
- Lines: mặc định _default_lines

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create and View Order | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Create and View Order
- Kích hoạt: nút Create and View Order trên đơn hàng khung
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: 
  - Số lượng đặt hàng phải nhỏ hơn hoặc bằng số lượng còn lại. Thiếu thì hệ thống báo "You can't order more than the remaining quantities"
  - Các dòng đơn hàng phải cùng loại tiền tệ. Thiếu thì hệ thống báo "Can not create Sale Order from Blanket Order lines with different currencies"
  - Danh sách dòng đơn hàng không được trống. Thiếu thì hệ thống báo "An order can't be empty"
- Các bước xử lý:
  1. Hệ thống lọc các dòng có số lượng lớn hơn 0.
  2. Hệ thống kiểm tra tính nhất quán của các thông tin sau từ các dòng đơn hàng: loại tiền tệ, danh mục hàng hóa, người dùng, điều khoản thanh toán, mã tham chiếu khách hàng và thẻ.
  3. Hệ thống chuẩn bị dữ liệu cho các dòng đơn hàng bao gồm: phân bổ phân tích, sản phẩm, tên sản phẩm, đơn vị tính, số thứ tự, đơn giá, dòng đơn hàng khung, số lượng sản phẩm, mã thuế và các thông tin bổ sung như nhà sản xuất hoặc đơn vị tính phụ.
  4. Hệ thống chuẩn bị dữ liệu cho đơn hàng bao gồm: khách hàng, nguồn gốc, người dùng, loại tiền tệ, danh mục hàng hóa, điều khoản thanh toán, danh sách dòng đơn hàng, tài khoản phân tích, mã tham chiếu khách hàng và thẻ.
  5. Hệ thống kiểm tra và gán dự án cho đơn hàng nếu đơn hàng khung không có dự án nhưng các dòng đơn hàng thuộc dự án.
  6. Hệ thống tạo đơn hàng bán mới từ dữ liệu đã chuẩn bị.
- Dữ liệu tự lấy: 
  - Khách hàng lấy từ khách hàng của dòng đơn hàng
  - Người dùng lấy từ người dùng của dòng đơn hàng
  - Loại tiền tệ lấy từ loại tiền tệ của đơn hàng của dòng đơn hàng
  - Danh mục hàng hóa lấy từ danh mục hàng hóa của đơn hàng của dòng đơn hàng
  - Điều khoản thanh toán lấy từ điều khoản thanh toán của đơn hàng của dòng đơn hàng
  - Mã tham chiếu khách hàng lấy từ mã tham chiếu khách hàng của đơn hàng của dòng đơn hàng
  - Thẻ lấy từ thẻ của đơn hàng của dòng đơn hàng
  - Tài khoản phân tích lấy từ tài khoản phân tích của đơn hàng khung
  - Dự án lấy từ dự án của đơn hàng khung hoặc dự án của đơn hàng của dòng đơn hàng
- Kết quả: sinh đơn hàng bán ở trạng thái chưa gửi; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Create and View Order | "An order can't be empty" | [?] |
| Bấm nút Create and View Order | "Can not create Sale Order from Blanket Order lines with different currencies" | [?] |
| Bấm nút Create and View Order | "You can't order more than the remaining quantities" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Blanket Order Id | - | Không sửa tay |

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
- Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên đơn hàng khung, hệ thống tự động tạo đơn bán.

Đơn bán được tạo dựa trên các dòng hàng có số lượng khác 0. Hệ thống kiểm tra số lượng đặt hàng so với số lượng còn lại. Nếu số lượng đặt hàng lớn hơn số lượng còn lại, hệ thống hiển thị thông báo lỗi và không cho phép tạo đơn.

Các thông tin từ đơn hàng khung được kiểm tra và đồng nhất trước khi tạo đơn bán bao gồm:
* Tiền tệ
* Bảng giá
* Người dùng
* Điều khoản thanh toán
* Số tham chiếu khách hàng
* Thẻ

Chưa xác định [?] các bút toán kế toán, phiếu kho, dự án hoặc lương phát sinh từ hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi trong mẫu đơn hàng khung.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và các quy tắc lọc. Đối với hệ thống đa công ty, mẫu dữ liệu này không có trường Công ty và không có quy tắc lọc theo Công ty.

Các nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống để vượt phân quyền. Vai trò của người dùng trong các tác vụ cụ thể chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-BH-003 | Trường Đơn hàng khung không có trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_blanket_order_wizard.md#trường) | Giữ nguyên vì trường này được sử dụng để lưu trữ dữ liệu nội bộ cho wizard. |
| HT-BH-004 | Trường Đơn hàng mua hàng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_blanket_order_wizard.md#trường) | Giữ nguyên vì trường này được định nghĩa trong mã nguồn nhưng không có trên giao diện. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ban_hang/sale_blanket_order_wizard.md](../../_tech/ban_hang/sale_blanket_order_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
