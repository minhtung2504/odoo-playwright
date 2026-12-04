---
title: mrp.production
linh_vuc: -
loai: chung_tu
model: mrp.production
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# mrp.production

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ sản xuất không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): chưa xác định [?]
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### mrp.production: Lệnh sản xuất: các trường nào tự động điền khi tạo lệnh sản xuất?
Cách hỏi khác: tự động điền sản xuất; trường tự động
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### mrp.production: Lệnh sản xuất: hệ thống có quy định xóa lệnh sản xuất ở trạng thái nào không?
Cách hỏi khác: xóa lệnh sản xuất; xóa sản xuất
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### mrp.production: Lệnh sản xuất: lệnh sản xuất có liên kết sang kho hay kế toán không?
Cách hỏi khác: ghi sổ sản xuất; liên kết kho
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### mrp.production: Lệnh sản xuất: số liệu trên báo cáo sản xuất lấy từ đâu?
Cách hỏi khác: báo cáo sản xuất; nguồn báo cáo
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Chưa có dữ kiện về các nút, số chứng từ, trường bắt buộc hoặc menu cho chứng từ sản xuất để viết hướng dẫn thao tác. [?]

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản sản xuất đơn giản
Chứng từ này không có trường trạng thái. Các bước chính của chức năng chưa xác định [?]. Hệ thống tự điền các trường chưa xác định [?]. Chứng từ được sinh chưa xác định [?]. Bút toán Nợ/Có chưa xác định [?].

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (0 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|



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

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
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
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện.

Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng. Các trường, nút và menu sẽ bị ẩn hoặc hiển thị dựa trên nhóm người dùng được gán. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống.

Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/kho_san_xuat/mrp_production.md](../../_tech/kho_san_xuat/mrp_production.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
