---
title: Loại yêu cầu mua hàng
linh_vuc: Mua hàng
loai: chung_tu
model: purchase.requisition.type
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Loại yêu cầu mua hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ loại yêu cầu mua hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo yêu cầu mua hàng mới, cập nhật thông tin yêu cầu mua hàng, xác nhận yêu cầu mua hàng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Loại yêu cầu mua hàng: Khi nào có thể sửa thông tin yêu cầu mua hàng?
Cách hỏi khác: Cập nhật yêu cầu mua hàng ở trạng thái nào?; Cho phép sửa yêu cầu mua hàng khi nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Loại yêu cầu mua hàng: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo yêu cầu mua hàng; Thông tin tự động điền là gì?
Hệ thống mặc định Trình tự là 1, Loại lựa chọn hợp đồng là Chọn nhiều RFQ (không phải duy nhất), Số lượng là Đặt số lượng theo cách thủ công, Chi tiết là Dùng chi tiết hợp đồng, Đang hoạt động là True và Chỉ áp dụng giá cho cùng sản phẩm là False.
Xem mục Giá trị tự động điền.

#### Loại yêu cầu mua hàng: Ai có quyền xóa loại yêu cầu mua hàng?
Cách hỏi khác: Ai được quyền xóa?; Quyền xóa thuộc về ai?
Người dùng thuộc nhóm Quản lý mua hàng có quyền đọc, ghi, tạo và xóa. Người dùng thuộc nhóm Người mua hàng chỉ có quyền xem. Xem mục Phân quyền.

#### Loại yêu cầu mua hàng: Dữ liệu hiển thị có bị giới hạn theo công ty không?
Cách hỏi khác: Có lọc dữ liệu theo công ty không?; Dữ liệu có bị giới hạn theo công ty không?
Vì hệ thống không có trường công ty và quy tắc lọc theo công ty nên dữ liệu hiển thị không bị giới hạn theo công ty [?]. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.

Danh mục cần khai báo trước: không có.

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Tạo yêu cầu mua hàng mới.
2. Cập nhật thông tin yêu cầu mua hàng.
3. Xác nhận yêu cầu mua hàng.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn loại yêu cầu mua hàng.
2. Nhập các thông tin bắt buộc:
   - Loại hợp đồng
   - Loại lựa chọn hợp đồng
   - Số lượng
   - Chi tiết
3. Hệ thống chưa xác định các nút và số chứng từ cho loại yêu cầu mua hàng này [?].
4. Hệ thống chưa xác định đường dẫn menu cho loại yêu cầu mua hàng này [?].

Kết quả: Hệ thống tạo mới bản ghi loại yêu cầu mua hàng với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản yêu cầu mua hàng cơ bản
1. Tạo yêu cầu mua hàng mới với các thông tin cần thiết.
2. Cập nhật thông tin yêu cầu mua hàng.
3. Xác nhận yêu cầu mua hàng.
Hệ thống tự điền các trường chưa xác định [?].
Chứng từ được sinh là yêu cầu mua hàng.
Bút toán Nợ/Có chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Loại hợp đồng | Agreement Type | Tên loại hợp đồng. | Chuẩn Odoo |
| Trình tự | Sequence | Số thứ tự hiển thị. | Chuẩn Odoo |
| Loại lựa chọn hợp đồng | Agreement Selection Type | Chọn loại hình mua hàng độc quyền hoặc không độc quyền. | Chuẩn bị ghi đè |
| Số lượng | Quantities | Số lượng bản sao. | Chuẩn Odoo |
| Chi tiết | Lines | Chi tiết bản sao. | Chuẩn Odoo |
| Đang hoạt động | Active | Trạng thái hoạt động của loại hợp đồng. | Chuẩn Odoo |
| Tạo hóa đơn | Create Bill | Xác định việc tạo hóa đơn. | Tùy chỉnh Xboss |
| Tạo phiếu tạm ứng | Create Advance Payment | Xác định việc tạo phiếu tạm ứng. | Tùy chỉnh Xboss |
| Chỉ áp dụng giá cho cùng sản phẩm | Just Apply Price Same Product | Chỉ áp dụng giá cho cùng sản phẩm. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Loại hợp đồng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Loại lựa chọn hợp đồng | Người dùng nhập | mặc định Chọn nhiều RFQ (không phải duy nhất) | Luôn bắt buộc | Luôn sửa được |
| Số lượng | Người dùng nhập | mặc định Đặt số lượng theo cách thủ công | Luôn bắt buộc | Luôn sửa được |
| Chi tiết | Người dùng nhập | mặc định Dùng chi tiết hợp đồng | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Tạo hóa đơn | Tự tính | tự tính từ Loại lựa chọn hợp đồng (có lưu) | - | Luôn sửa được |
| Tạo phiếu tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Chỉ áp dụng giá cho cùng sản phẩm | Người dùng nhập | mặc định False | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại lựa chọn hợp đồng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chỉ chọn một RFQ (duy nhất) | Chọn một yêu cầu báo giá duy nhất. |
| Chọn nhiều RFQ (không phải duy nhất) | - |
| Không tạo yêu cầu báo giá | Không tạo yêu cầu báo giá. |

Giá trị của Số lượng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dùng số lượng hợp đồng | - |
| Đặt số lượng theo cách thủ công | - |

Giá trị của Chi tiết:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dùng chi tiết hợp đồng | - |
| Không tự động tạo chi tiết RFQ | - |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 1
- Loại lựa chọn hợp đồng: mặc định Chọn nhiều RFQ (không phải duy nhất)
- Số lượng: mặc định Đặt số lượng theo cách thủ công
- Chi tiết: mặc định Dùng chi tiết hợp đồng
- Đang hoạt động: mặc định True
- Chỉ áp dụng giá cho cùng sản phẩm: mặc định False

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tạo hóa đơn

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

không có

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

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa.
- Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| User | có | - | - | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người mua hàng có quyền xem loại yêu cầu mua hàng, trong khi Quản lý mua hàng có quyền đọc, ghi, tạo và xóa.

Quyền truy cập được gộp theo nhóm: người dùng có quyền nếu thuộc ít nhất một nhóm có quyền tương ứng. Quy tắc lọc bản ghi áp dụng đồng thời cho mọi người dùng. Vì hệ thống không có trường công ty và quy tắc lọc theo công ty, dữ liệu hiển thị không bị giới hạn theo công ty [?].

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/purchase_requisition_type.md](../../_tech/ke_toan_tai_chinh/purchase_requisition_type.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
