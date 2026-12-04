---
title: Cửa sổ chọn chi tiết BOQ
linh_vuc: Dự án & Thi công
loai: wizard
model: ipc.boq.select.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Cửa sổ chọn chi tiết BOQ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cửa sổ hỗ trợ tạo hóa đơn cho CĐTV
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn mặt hàng cần thiết từ danh sách rồi nhấn nút Add to Invoice
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Add to Invoice mở cửa sổ tạo hóa đơn mới với dữ liệu đã chọn
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Cửa sổ chọn chi tiết BOQ có nút Create Invoice làm gì?
Cách hỏi khác: -
Nút Create Invoice thực hiện tạo hóa đơn dựa trên thông tin cấu hình. Nếu Loại thanh toán là progress_value_adjustment, hệ thống thực hiện tạo hóa đơn điều chỉnh.
Xem mục Wizard.

#### Cửa sổ chọn chi tiết BOQ có nút Create Vendor Bill làm gì?
Cách hỏi khác: -
Nút Create Vendor Bill được sử dụng khi Is Customer Ipc là đúng.
Xem mục Wizard.

#### Cửa sổ chọn chi tiết BOQ có nút Add Lines from BOQ khi nào?
Cách hỏi khác: -
Nút này hiện khi Cấu hình khác Gộp dòng.
Xem mục Wizard.

#### Cửa sổ chọn chi tiết BOQ có thể hủy thao tác khi nào?
Cách hỏi khác: -
Hệ thống cho phép hủy thao tác nếu người dùng không nhấn vào các nút thực thi hành động.
Xem mục Wizard.

#### Cửa sổ chọn chi tiết BOQ có cho phép sửa hoặc xóa khi nào?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Cửa sổ chọn chi tiết BOQ có giới hạn số bản ghi khi xử lý hàng loạt không?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Cửa sổ chọn chi tiết BOQ: các trường tự động điền là gì
Cách hỏi khác: trường tự động điền; tự động điền trường nào
Trường IPC mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Cửa sổ chọn chi tiết BOQ: ai có quyền thực hiện thao tác
Cách hỏi khác: ai được làm; quyền thực hiện
Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi trong cửa sổ chọn báo giá.
Xem mục Phân quyền.

#### Cửa sổ chọn chi tiết BOQ: nút Add to Invoice xử lý như thế nào
Cách hỏi khác: nút Add to Invoice làm gì; xử lý như thế nào
Hệ thống cập nhật dòng mới vào danh sách dòng của cửa sổ chọn hóa đơn với mô tả từ Cửa sổ chọn chi tiết BOQ và mở cửa sổ tạo hóa đơn mới với dữ liệu đã chọn.
Xem mục Nút bấm và chức năng.

#### Cửa sổ chọn chi tiết BOQ: các trường lấy từ IPC là gì
Cách hỏi khác: lấy từ IPC trường nào; trường nào lấy từ IPC
Trường Is Customer Ipc và Loại thanh toán lấy từ IPC.
Xem mục Cửa sổ hỗ trợ tạo hóa đơn cho CĐTV.

#### Cửa sổ chọn chi tiết BOQ: các trường mặc định là gì
Cách hỏi khác: mặc định là gì; trường mặc định
Cấu hình mặc định là Gộp dòng, Khoản phạt thanh toán mặc định là Bao gồm khoản khấu trừ vào hóa đơn, Điều chỉnh Loại mặc định là Điều chỉnh tăng, BOQ Type/Product Type mặc định là Cả hai, Loại hoá đơn mặc định là Hoá đơn, Chính sách thuế mặc định là Single và Line Selection mặc định là Tất cả dòng.
Xem mục Cửa sổ hỗ trợ tạo hóa đơn cho CĐTV.

## Cấu hình trước khi dùng

Mở cửa sổ chọn chi tiết BOQ tại menu: không có.

Danh mục cần khai báo trước:
- Trình trợ giúp / Trình tạo
- IPC

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Cửa sổ chọn chi tiết BOQ không có trường trạng thái.

### Các bước chính của chức năng
1. Chọn các mặt hàng cần thiết từ danh sách.
2. Nhấn nút Add to Invoice để đưa vào hóa đơn.

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Add to Invoice** [?].

## Hướng dẫn thao tác

1. Nhấn nút Add to Invoice.
2. Hệ thống thực hiện các bước tiếp theo chưa xác định [?].

## Kịch bản minh họa

Người dùng chọn các mặt hàng cần thiết từ danh sách trong Cửa sổ chọn chi tiết BOQ. Sau đó, người dùng nhấn nút Add to Invoice.

Hệ thống thực hiện các bước sau:
1. Cập nhật dòng mới vào danh sách dòng của cửa sổ chọn hóa đơn với mô tả lấy từ Cửa sổ chọn chi tiết BOQ.
2. Mở cửa sổ tạo hóa đơn mới với dữ liệu đã chọn.

Số liệu minh họa:
- Mô tả mặt hàng: "Máy bơm nước"
- Số lượng: 1
- Đơn giá: 1.000.000
- Tổng tiền: 1.000.000

Kết quả:
- Hệ thống sinh cửa sổ tạo hóa đơn mới.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống chưa xác định hành vi sau khi nhấn nút **Add to Invoice** [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trình trợ giúp / Trình tạo | Wizard Id | Chọn trình trợ giúp tạo hóa đơn cho CĐTV. | Tùy chỉnh Xboss |
| Chọn dòng BOQ | Select BOQ Lines | Chọn các dòng hạng mục BOQ. | Tùy chỉnh Xboss |
| Nhóm mô tả | Group Description | Nhóm mô tả nội dung. | Tùy chỉnh Xboss |
| IPC | IPC | - | Tùy chỉnh Xboss |
| BOQ khả dụng | Available Boq Line Ids | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trình trợ giúp / Trình tạo | Người dùng nhập | - | - | Luôn sửa được |
| Chọn dòng BOQ | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm mô tả | Người dùng nhập | - | - | Luôn sửa được |
| IPC | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| BOQ khả dụng | Tự tính | tự tính từ Trình trợ giúp / Trình tạo | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- IPC: mặc định tính lúc tạo mới [Code]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Add to Invoice | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Add to Invoice
- Kích hoạt: nút Add to Invoice trên Cửa sổ chọn chi tiết BOQ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật dòng mới vào danh sách dòng của cửa sổ chọn hóa đơn với mô tả từ mô tả của Cửa sổ chọn chi tiết BOQ
  2. Hệ thống mở cửa sổ tạo hóa đơn mới với dữ liệu đã chọn
- Dữ liệu tự lấy: mô tả lấy từ Cửa sổ chọn chi tiết BOQ
- Kết quả: sinh cửa sổ tạo hóa đơn mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Mức tin cậy: [Code+View]

### Cửa sổ hỗ trợ tạo hóa đơn cho CĐTV

Mở từ nút Add to Invoice.

Cần chọn bản ghi trước khi mở cửa sổ này chưa xác định [?].

Các trường nhập và mặc định:
*   Cấu hình: Luôn bắt buộc, mặc định là Gộp dòng.
*   Khoản phạt thanh toán: Luôn bắt buộc, mặc định là Bao gồm khoản khấu trừ vào hóa đơn.
*   Thu hồi tạm ứng: Điền khi đổi IPC, Khoản phạt thanh toán, Là đợt thanh toán cuối cùng.
*   Is Customer Ipc: Lấy từ IPC.
*   Loại thanh toán: Lấy từ IPC.
*   Điều chỉnh Loại: Mặc định là Điều chỉnh tăng.
*   Source Invoice: Bắt buộc khi Loại thanh toán là progress_value_adjustment.
*   Điều chỉnh IPC: Lấy từ IPC.
*   BOQ Type/Product Type: Mặc định là Cả hai.
*   Loại hoá đơn: Mặc định là Hoá đơn.
*   Chính sách thuế: Mặc định là Single.
*   Line Selection: Mặc định là Tất cả dòng.
*   Service Lines: Tự tính từ IPC, Line from BOQ, Line Selection.
*   Product/Consumable Lines: Tự tính từ IPC, Line from BOQ, Line Selection.
*   Line from BOQ: Chưa xác định [?].
*   Line from Aggregated Tax: Chưa xác định [?].

Các nút chức năng:
*   Add Lines from BOQ: Hiện khi Cấu hình khác Gộp dòng.
*   Create Invoice: Luôn hiện.
*   Create Vendor Bill: Hiện khi Is Customer Ipc.

Kết quả:
*   Nút Create Invoice thực hiện tạo hóa đơn dựa trên thông tin cấu hình. Nếu Loại thanh toán là progress_value_adjustment, hệ thống thực hiện tạo hóa đơn điều chỉnh.
*   Hệ thống tự động đính kèm các chứng từ yêu cầu vào hóa đơn nếu có dữ liệu liên quan.
*   Nút Create Vendor Bill được sử dụng khi Is Customer Ipc là đúng.

Hệ thống cho phép hủy thao tác nếu người dùng không nhấn vào các nút thực thi hành động.

Giới hạn số bản ghi khi xử lý hàng loạt chưa xác định [?].

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện chỉnh sửa và xóa

*   Thêm/Sửa: Chưa xác định [?].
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
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi trong cửa sổ chọn báo giá.

Quyền truy cập được gộp từ các nhóm mà người dùng tham gia. Quy tắc lọc bản ghi áp dụng đồng thời cho mọi người; nếu không có quy tắc lọc nào được thiết lập, người dùng thấy toàn bộ dữ liệu. Hệ thống không có trường công ty trên mẫu dữ liệu này và không có quy tắc lọc theo công ty.

Các trường, nút và menu được hiển thị dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền khi cần thiết. Vai trò Quản lý dự án có quyền thực hiện các thao tác trên báo giá [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/ipc_boq_select_wizard.md](../../_tech/du_an_thi_cong/ipc_boq_select_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
