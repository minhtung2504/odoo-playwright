---
title: contract.detail
linh_vuc: Dự án & Thi công
loai: chung_tu
model: contract.detail
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# contract.detail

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

#### contract.detail: Chi tiết hợp đồng: Khi nào có thể chỉnh sửa dữ liệu trong Chi tiết hợp đồng?
Cách hỏi khác: Sửa dữ liệu khi nào?; Điều kiện chỉnh sửa là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### contract.detail: Chi tiết hợp đồng: Hệ thống tự động điền giá trị nào khi tạo mới?
Cách hỏi khác: Giá trị mặc định khi tạo mới?; Trường nào tự động điền?
Hệ thống mặc định điền giá trị 10 cho trường Thứ tự.
Xem mục Giá trị tự động điền.

#### contract.detail: Chi tiết hợp đồng: Trường Thứ tự khi tạo mới có tự động điền không?
Cách hỏi khác: Thứ tự mặc định là bao nhiêu?; Khi tạo mới trường Thứ tự lấy giá trị nào?
Trường Thứ tự mặc định là 10 khi tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Đơn mua hàng (viết tắt: đơn mua)
- Sale Order
- Currency
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
Chưa xác định [?]

## Kịch bản minh họa

Chứng từ không có trường trạng thái.
Các bước chính của chức năng chưa xác định [?].
Chứng từ không có công thức tính riêng.
Chứng từ không có phát sinh sang phân hệ khác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Sale Order | Sale Order | Liên kết với Đơn bán hàng. | Tùy chỉnh Xboss |
| Đơn mua hàng (viết tắt: đơn mua) | Purchase Order | Liên kết với Đơn mua hàng. | Tùy chỉnh Xboss |
| Thứ tự | Sequence | Số thứ tự của bản ghi. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả nội dung bản ghi. | Tùy chỉnh Xboss |
| Reference Number | Reference Number | - | Tùy chỉnh Xboss |
| Effective Date | Effective Date | Ngày có hiệu lực. | Tùy chỉnh Xboss |
| Amount Subtotal | Amount Subtotal | Tổng số tiền chưa bao gồm thuế. | Tùy chỉnh Xboss |
| Currency | Currency | Loại tiền tệ sử dụng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Sale Order | Người dùng nhập | - | - | Luôn sửa được |
| Đơn mua hàng (viết tắt: đơn mua) | Người dùng nhập | - | - | Luôn sửa được |
| Thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Reference Number | Người dùng nhập | - | - | Luôn sửa được |
| Effective Date | Người dùng nhập | - | - | Luôn sửa được |
| Amount Subtotal | Người dùng nhập | - | - | Luôn sửa được |
| Currency | Tự lấy | lấy từ Sale Order | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Thứ tự: mặc định 10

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

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền xem, tạo, sửa và xóa dữ liệu trong mục Chi tiết hợp đồng.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Đối với hệ thống đa công ty, mẫu dữ liệu Chi tiết hợp đồng không có trường Công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống [?].

Vai trò Người dùng nội bộ có quyền thực hiện các thao tác trên Chi tiết hợp đồng [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-056 | Trường Đơn hàng bán hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/contract_detail.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc báo cáo. |
| HT-DA-057 | Trường Đơn hàng mua không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc thao tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/contract_detail.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm hoặc tính toán. |
| HT-DA-058 | Trường Sequence không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/contract_detail.md#trường) | cần hỏi khách |
| HT-DA-059 | Trường Mô tả không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Mô tả. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/contract_detail.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được triển khai trên giao diện. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/contract_detail.md](../../_tech/du_an_thi_cong/contract_detail.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
