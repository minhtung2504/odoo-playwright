---
title: basemodel.masterdata.modify.inherit
linh_vuc: -
loai: chung_tu
model: basemodel.masterdata.modify.inherit
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# basemodel.masterdata.modify.inherit

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện chỉnh sửa dữ liệu gốc và hệ thống cập nhật thông tin dựa trên dữ liệu mới nhập.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### basemodel.masterdata.modify.inherit: masterdata.modify.edit: Khi nào hệ thống cho phép chỉnh sửa dữ liệu?
Cách hỏi khác: Điều kiện sửa chứng từ là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng trạng thái.

#### basemodel.masterdata.modify.inherit: masterdata.modify.create: Làm thế nào để tạo mới chứng từ?
Cách hỏi khác: Các bước tạo mới chứng từ?
Nhấn nút chưa xác định [?] sau khi nhập các thông tin vào các trường chưa xác định [?] tại menu chưa xác định [?]. Hệ thống tạo mới chứng từ với các thông tin đã nhập.
Xem mục Tạo mới.

#### basemodel.masterdata.modify.inherit: masterdata.modify.inherit: Ai có quyền xem và chỉnh sửa dữ liệu?
Cách hỏi khác: Phân quyền dữ liệu; Ai được quyền truy cập?
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quyền của nhóm. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng.
Xem mục Phân quyền.

#### basemodel.masterdata.modify.inherit: masterdata.modify.inherit: Có trường nào tự động điền giá trị không?
Cách hỏi khác: Giá trị tự động điền; Trường tự lấy dữ liệu?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Thực hiện chỉnh sửa dữ liệu gốc.
2. Hệ thống cập nhật thông tin dựa trên dữ liệu mới nhập.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản chỉnh sửa dữ liệu gốc
Người dùng thực hiện chỉnh sửa dữ liệu gốc trên hệ thống. Hệ thống cập nhật thông tin dựa trên dữ liệu mới nhập. Chứng từ không có trường trạng thái. Hệ thống tự điền các trường hệ thống [?].

Số liệu minh họa:
- Dữ liệu cũ: [?]
- Dữ liệu mới: [?]

Chứng từ được sinh:
- [?]

Bút toán:
- [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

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

Chi tiết điều kiện chỉnh sửa và xóa

- Cho phép thêm/xóa khi trạng thái là chưa xác định [?].
- Cho phép xóa chứng từ khi trạng thái là chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/master_data/basemodel_masterdata_modify_inherit.md](../../_tech/master_data/basemodel_masterdata_modify_inherit.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
