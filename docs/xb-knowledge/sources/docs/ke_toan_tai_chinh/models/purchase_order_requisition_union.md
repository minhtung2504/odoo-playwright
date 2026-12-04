---
title: purchase.order.requisition.union
linh_vuc: Mua hàng
loai: chung_tu
model: purchase.order.requisition.union
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# purchase.order.requisition.union

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ yêu cầu mua hàng hợp nhất
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo yêu cầu mua hàng hợp nhất, duyệt yêu cầu mua hàng hợp nhất, xác nhận yêu cầu mua hàng hợp nhất
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### purchase.order.requisition.union: Yêu cầu mua hàng hợp nhất: Hệ thống có cho phép sửa thủ công số hóa đơn không?
Cách hỏi khác: Có sửa được số hóa đơn không?
Hệ thống không cho phép chỉnh sửa số hóa đơn tại mọi trạng thái. Xem mục Sửa và xóa theo trạng thái.

#### purchase.order.requisition.union: Yêu cầu mua hàng hợp nhất: Hệ thống có tự động điền thông tin nào cho yêu cầu mua hàng hợp nhất không?
Cách hỏi khác: Tự động điền thông tin
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: không có.
Danh mục cần khai báo trước:
- Đối tượng thụ hưởng
- Tiền tệ
- Công ty
- Đơn mua hàng
- Hợp đồng mua hàng
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
- Tạo yêu cầu mua hàng hợp nhất.
- Duyệt yêu cầu mua hàng hợp nhất.
- Xác nhận yêu cầu mua hàng hợp nhất.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường bắt buộc chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ yêu cầu mua hàng hợp nhất.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản yêu cầu mua hàng hợp nhất đơn giản
1. Tạo yêu cầu mua hàng hợp nhất: Người dùng tạo yêu cầu mua hàng hợp nhất với các mặt hàng cần mua. Hệ thống tự điền các trường thông tin bắt buộc.
2. Duyệt yêu cầu mua hàng hợp nhất: Người dùng thực hiện duyệt yêu cầu mua hàng hợp nhất.
3. Xác nhận yêu cầu mua hàng hợp nhất: Người dùng xác nhận yêu cầu mua hàng hợp nhất.

Hệ thống không phát sinh chứng từ hoặc bút toán trong các bước này. Các bước tiếp theo của quy trình chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số hóa đơn/chứng từ | Reference | Số hóa đơn/chứng từ | Tùy chỉnh Xboss |
| Đối tượng thụ hưởng | Partner | Đối tượng thụ hưởng | Tùy chỉnh Xboss |
| Hạn chót TT | Deadline | Hạn chót TT | Tùy chỉnh Xboss |
| Số tiền | Amount | Số tiền | Tùy chỉnh Xboss |
| Số tiền còn lại | Residual Amount | - | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Tiền tệ | Tùy chỉnh Xboss |
| Công ty | Company | : | Tùy chỉnh Xboss |
| Đơn mua hàng | Purchase Order | - | Tùy chỉnh Xboss |
| Hợp đồng mua hàng | Blanket Order | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số hóa đơn/chứng từ | Hệ thống điền | - | - | Không sửa tay |
| Đối tượng thụ hưởng | Hệ thống điền | - | - | Không sửa tay |
| Hạn chót TT | Hệ thống điền | - | - | Không sửa tay |
| Số tiền | Hệ thống điền | - | - | Không sửa tay |
| Số tiền còn lại | Hệ thống điền | - | - | Không sửa tay |
| Tiền tệ | Hệ thống điền | - | - | Không sửa tay |
| Công ty | Hệ thống điền | - | - | Không sửa tay |
| Đơn mua hàng | Hệ thống điền | - | - | Không sửa tay |
| Hợp đồng mua hàng | Hệ thống điền | - | - | Không sửa tay |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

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
| Số hóa đơn/chứng từ | Tất cả | Không sửa tay |
| Đối tượng thụ hưởng | Tất cả | Không sửa tay |
| Hạn chót TT | Tất cả | Không sửa tay |
| Số tiền | Tất cả | Không sửa tay |
| Số tiền còn lại | Tất cả | Không sửa tay |
| Tiền tệ | Tất cả | Không sửa tay |
| Công ty | Tất cả | Không sửa tay |
| Đơn mua hàng | Tất cả | Không sửa tay |
| Hợp đồng mua hàng | Tất cả | Không sửa tay |

Chi tiết thay đổi:
- Hệ thống không cho phép chỉnh sửa bất kỳ trường nào trong danh sách trên tại mọi trạng thái.
- Chưa xác định [?] điều kiện thêm hoặc xóa dữ liệu.
- Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm người dùng cơ bản được quyền xem các bản ghi yêu cầu mua hàng.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Hệ thống kiểm tra quyền dựa trên trường công ty và quy tắc lọc theo công ty. Các trường, nút và menu được hiển thị dựa trên nhóm người dùng.

Hệ thống hỗ trợ thực hiện các chức năng vượt phân quyền khi cần thiết. Vai trò người dùng cơ bản có quyền xem bản ghi [?].

> **Lưu ý:** Quy tắc lọc bản ghi yêu cầu điều kiện đồng thời để áp dụng cho mọi người.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-075 | Trường Mã tham chiếu không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/purchase_order_requisition_union.md#trường) | Giữ nguyên. |
| HT-KT-076 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào đã quét. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để hiển thị thông tin. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/purchase_order_requisition_union.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/purchase_order_requisition_union.md](../../_tech/ke_toan_tai_chinh/purchase_order_requisition_union.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
