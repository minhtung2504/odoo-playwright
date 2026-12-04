---
title: re.loan.note.interest.line
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: re.loan.note.interest.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# re.loan.note.interest.line

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Ghi chú lãi vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo và nhập thông tin chi tiết cho dòng lãi vay rồi lưu và cập nhật dữ liệu vào hệ thống
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### re.loan.note.interest.line: Ghi chú lãi vay: Hệ thống có cho phép sửa hoặc xóa chứng từ khi nào?
Cách hỏi khác: Điều kiện xóa chứng từ; Khi nào được sửa chứng từ
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### re.loan.note.interest.line: Ghi chú lãi vay: Tại sao không thể thực hiện một số thao tác trên chứng từ?
Cách hỏi khác: Có quy tắc chặn nào không; Tại sao bị chặn
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### re.loan.note.interest.line: ghi_chu_lai_vay.phan_quyen: Ai có quyền tạo và chỉnh sửa ghi chú lãi vay?
Cách hỏi khác: Ai được phép làm?; quyền truy cập
Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Vai trò cụ thể của từng người dùng chưa xác định [?].
Xem mục Phân quyền.

#### re.loan.note.interest.line: ghi_chu_lai_vay.sua_xoa: Có thể xóa chứng từ ghi chú lãi vay khi nào?
Cách hỏi khác: Xóa khi nào?; điều kiện xóa
Cho phép xóa chứng từ khi trạng thái là chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Tạo và nhập thông tin chi tiết cho dòng lãi vay.
2. Lưu và cập nhật dữ liệu vào hệ thống.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Ghi chú lãi vay không chứa thông tin về nút, số chứng từ, trường bắt buộc, menu và các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Chưa xác định [?].
2. Chưa xác định [?].
Kết quả: Chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo dòng lãi vay
1. Người dùng tạo mới dòng lãi vay và nhập các thông tin chi tiết.
2. Hệ thống lưu và cập nhật dữ liệu vào hệ thống.
3. Hệ thống tự điền các trường chưa xác định [?].
4. Chứng từ được sinh là dòng lãi vay.
5. Bút toán Nợ/Có chưa xác định [?].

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

Chi tiết điều kiện:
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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò cụ thể của từng người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/re_loan_note_interest_line.md](../../_tech/ke_toan_tai_chinh/re_loan_note_interest_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
