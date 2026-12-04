---
title: purchase.order.retention
linh_vuc: Dự án & Thi công
loai: chung_tu
model: purchase.order.retention
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# purchase.order.retention

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### purchase.order.retention: Giữ hàng: Tổng giá trị của bản ghi này là bao nhiêu?
Cách hỏi khác: Cách tính tổng giá trị; Công thức tính tổng giá trị
Hệ thống lấy giá trị từ trường Tổng giá trị của Đơn mua hàng liên kết với bản ghi. Nếu không có Đơn mua hàng, giá trị là 0.0. Xem mục Công thức tính.

#### purchase.order.retention: Giữ hàng: Tại sao không thể chỉnh sửa các bút toán?
Cách hỏi khác: Tại sao không sửa được bút toán; Lỗi không sửa được bút toán
Các bút toán không thể chỉnh sửa khi trạng thái của chứng từ ở trạng thái Khóa khi luôn khóa trên một số màn hình. Xem mục Sửa và xóa theo trạng thái.

#### purchase.order.retention: Giữ hàng: Những trường nào tự động cập nhật khi lưu?
Cách hỏi khác: Các trường tự động điền là gì?
Các trường bao gồm Các bút toán, Tổng giá trị, Giá trị giữ thực tế, Giá trị đã thanh toán. Xem mục Giá trị tự động điền.

#### purchase.order.retention: Đơn hàng giữ lại: Giá trị đã thanh toán được tính như thế nào?
Cách hỏi khác: Cách tính giá trị đã thanh toán; Công thức tính giá trị đã thanh toán
Giá trị đã thanh toán bằng cách lấy trị tuyệt đối của tổng số dư trừ đi trị tuyệt đối của tổng số dư còn lại. Hệ thống lọc các dòng của bút toán có tài khoản kế toán trùng với tài khoản mặc định của nhật ký kế toán. Xem mục Công thức tính.

#### purchase.order.retention: Đơn hàng giữ lại: Tổng giá trị của bản ghi được lấy từ đâu?
Cách hỏi khác: Tổng giá trị lấy từ đâu; Cách tính tổng giá trị
Tổng giá trị lấy từ trường Tổng giá trị của Đơn mua hàng liên kết với bản ghi. Nếu không có Đơn mua hàng, giá trị là 0.0. Xem mục Công thức tính.

#### purchase.order.retention: Đơn hàng giữ lại: Ai có quyền thực hiện các thao tác trên đơn hàng giữ lại?
Cách hỏi khác: Phân quyền đơn hàng giữ lại; Ai được quyền xem sửa đơn hàng giữ lại
Người dùng thuộc nhóm người dùng cơ bản được quyền xem, tạo, sửa và xóa các bản ghi trong đơn hàng giữ lại. Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Xem mục Phân quyền.

#### purchase.order.retention: Đơn hàng giữ lại: Các trường nào tự động cập nhật khi lưu?
Cách hỏi khác: Trường tự động điền khi lưu; Các trường tự động tính
Các trường Các bút toán, Tổng giá trị, Giá trị giữ thực tế, Giá trị đã thanh toán sẽ tự động cập nhật khi lưu. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có
Danh mục cần khai báo trước:
- Đơn mua hàng
- Tiền tệ
- Công ty
Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản giữ hàng đơn giản

Bối cảnh: Doanh nghiệp thực hiện giữ lại một phần giá trị đơn hàng để đảm bảo chất lượng sản phẩm.

Các bước thực hiện:
1. Tạo bản ghi giữ hàng liên kết với Đơn mua hàng.
2. Hệ thống tự động điền Tổng giá trị dựa trên giá trị của Đơn mua hàng liên kết. Nếu không có Đơn mua hàng, giá trị là 0.0.
3. Thực hiện các bút toán liên quan đến bản ghi giữ hàng.
4. Hệ thống tính toán các giá trị sau:
    - Giá trị giữ thực tế: Tổng số tiền của các bút toán có mã định danh giữ hàng trùng với bản ghi hiện tại.
    - Giá trị đã thanh toán: Giá trị tuyệt đối của tổng số dư trừ đi giá trị tuyệt đối của tổng số dư còn lại từ các dòng bút toán có tài khoản kế toán trùng với tài khoản mặc định của nhật ký kế toán.

Bút toán:
- Không có dữ kiện về các bút toán cụ thể.

Chứng từ được sinh:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đơn mua hàng (viết tắt: đơn mua) | Purchase Order | Chọn đơn mua hàng. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lý đơn đơn hàng. | Tùy chỉnh Xboss |
| Các bút toán | Journal Entries | Xem danh sách các bút toán. | Tùy chỉnh Xboss |
| Tổng giá trị | Amount Total | Tổng giá trị của đơn mua. | Tùy chỉnh Xboss |
| Giá trị giữ thực tế | Actual Amount | Giá trị giữ thực tế. | Tùy chỉnh Xboss |
| Giá trị đã thanh toán | Amount Paid | Giá trị đã thanh toán. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đơn mua hàng (viết tắt: đơn mua) | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Đơn mua hàng (viết tắt: đơn mua) | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Đơn mua hàng (viết tắt: đơn mua) | - | Luôn sửa được |
| Các bút toán | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tổng giá trị | Tự tính | tự tính từ Đơn mua hàng (viết tắt: đơn mua) (có lưu) | - | Luôn sửa được |
| Giá trị giữ thực tế | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Giá trị đã thanh toán | Tự tính | tự tính (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Các bút toán, Tổng giá trị, Giá trị giữ thực tế, Giá trị đã thanh toán

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Giá trị giữ thực tế
Công thức: Tổng số tiền của các bút toán liên quan đến bản ghi hiện tại.
Cách tính: Hệ thống lấy tổng giá trị từ các bút toán thuộc các bản ghi giữ hàng có mã định danh giữ hàng trùng với bản ghi hiện tại. [Code]

Giá trị đã thanh toán
Công thức: Giá trị tuyệt đối của tổng số dư trừ đi giá trị tuyệt đối của tổng số dư còn lại.
Cách tính: Hệ thống lọc các dòng của bút toán có tài khoản kế toán trùng với tài khoản mặc định của nhật ký kế toán. Giá trị được tính bằng cách lấy trị tuyệt đối của tổng số dư trừ đi trị tuyệt đối của tổng số dư còn lại. [Code]

Tổng giá trị
Công thức: Tổng giá trị của Đơn mua hàng.
Cách tính: Hệ thống lấy giá trị từ trường Tổng giá trị của Đơn mua hàng liên kết với bản ghi. Nếu không có Đơn mua hàng, giá trị là 0.0. [Code]

Các bút toán
Không có.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Các bút toán | Khóa khi luôn khóa trên một số màn hình | Không thể chỉnh sửa |
| - | - | - |

Chi tiết điều kiện:
- Các bút toán: Không thể chỉnh sửa khi trạng thái của chứng từ ở trạng thái Khóa khi luôn khóa trên một số màn hình [?].
- Xóa chứng từ: Chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng cơ bản được quyền xem, tạo, sửa và xóa các bản ghi trong đơn hàng giữ lại.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống [?]. Vai trò người dùng cơ bản có quyền thực hiện các thao tác trên đơn hàng giữ lại [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-046 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Người dùng không thể thấy hoặc chọn Tiền tệ trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_retention.md#trường) | Giữ nguyên vì trường này được dùng để tính toán và lưu trữ dữ liệu cho các trường Số tiền tổng cộng, Số tiền thực tế, và Số tiền đã thanh toán. |
| HT-DA-047 | Trường Công ty không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị trường này không ảnh hưởng đến tính toán của các trường khác. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_retention.md#trường) | Giữ nguyên vì trường này được dùng để lưu trữ dữ liệu và tính toán. |
| HT-DA-048 | Trường Tổng tiền chưa được hiển thị trên giao diện người dùng. | Người dùng không thể thấy giá trị tổng tiền trên các màn hình hiện tại. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_retention.md#trường) | Giữ nguyên vì trường này được tính toán tự động dựa trên đơn hàng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/purchase_order_retention.md](../../_tech/du_an_thi_cong/purchase_order_retention.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
