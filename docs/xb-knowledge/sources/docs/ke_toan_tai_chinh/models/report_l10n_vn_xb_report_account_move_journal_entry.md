---
title: report.l10n_vn_xb.report_account_move_journal_entry
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: report.l10n_vn_xb.report_account_move_journal_entry
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# report.l10n_vn_xb.report_account_move_journal_entry

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem báo cáo bút toán nhật ký theo loại tài khoản và loại nghiệp vụ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### report.l10n_vn_xb.report_account_move_journal_entry: Báo cáo bút toán nhật ký: Báo cáo này có các loại báo cáo nào?
Cách hỏi khác: Có những loại báo cáo nào cho bút toán nhật ký?; Các loại báo cáo bút toán nhật ký?
Hệ thống có các loại báo cáo: Xem báo cáo bút toán nhật ký, Xem báo cáo bút toán nhật ký theo loại tài khoản, và Xem báo cáo bút toán nhật ký theo loại tài khoản và loại nghiệp vụ. Xem mục Quy trình.

#### report.l10n_vn_xb.report_account_move_journal_entry: Báo cáo bút toán nhật ký: Hệ thống có tự động điền giá trị nào cho báo cáo này không?
Cách hỏi khác: Có giá trị tự động điền không?; Báo cáo có tự điền gì không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

#### report.l10n_vn_xb.report_account_move_journal_entry: Báo cáo bút toán nhật ký: Có thể sửa hoặc xóa báo cáo khi nào?
Cách hỏi khác: Khi nào được phép sửa báo cáo?; Điều kiện xóa báo cáo là gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### report.l10n_vn_xb.report_account_move_journal_entry: Báo cáo bút toán nhật ký: Bấm nút chức năng trên báo cáo này sẽ làm gì?
Cách hỏi khác: Các nút bấm trên báo cáo có tác dụng gì?; Nút bấm trên báo cáo làm gì?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### report.l10n_vn_xb.report_account_move_journal_entry: Báo cáo bút toán nhật ký: Báo cáo bút toán nhật ký có tự động điền trường nào không?
Cách hỏi khác: Có trường nào tự động điền không?; Các trường tự động điền?
Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]
Xem mục Các trường.

## Cấu hình trước khi dùng

không có

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Xem báo cáo bút toán nhật ký.
- Xem báo cáo bút toán nhật ký theo loại tài khoản.
- Xem báo cáo bút toán nhật ký theo loại tài khoản và loại nghiệp vụ.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
Chưa xác định [?]

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản xem báo cáo bút toán nhật ký theo loại tài khoản và loại nghiệp vụ

Người dùng xem báo cáo bút toán nhật ký theo loại tài khoản và loại nghiệp vụ để kiểm tra các bút toán phát sinh trong nhật ký.

1. Người dùng chọn loại tài khoản và loại nghiệp vụ cần xem trên báo cáo.
2. Hệ thống hiển thị danh sách các bút toán nhật ký tương ứng với loại tài khoản và loại nghiệp vụ đã chọn.
3. Báo cáo hiển thị các thông tin sau:
   - Ngày ghi sổ: Hệ thống tự điền dựa trên ngày của bút toán nhật ký.
   - Số tham chiếu: Hệ thống tự điền dựa trên số tham chiếu của bút toán nhật ký.
   - Nội dung: Nội dung của bút toán nhật ký.
   - Tài khoản: Tài khoản ghi sổ của bút toán nhật ký.
   - Số tiền: Số tiền của bút toán nhật ký.
   - Bút toán Nợ/Có: Hệ thống hiển thị bút toán Nợ/Có dựa trên tài khoản ghi sổ và số tiền của bút toán nhật ký.

Số liệu minh họa:
- Ngày ghi sổ: 01/01/2024
- Số tham chiếu: INV/2024/001
- Nội dung: Bút toán mẫu
- Tài khoản: Tài khoản lấy từ trường Tài khoản ghi sổ trên bút toán nhật ký
- Số tiền: 1.000.000
- Bút toán Nợ/Có: Hệ thống hiển thị bút toán Nợ/Có dựa trên tài khoản lấy từ trường Tài khoản ghi sổ trên bút toán nhật ký và số tiền 1.000.000.

### Kịch bản xem báo cáo bút toán nhật ký theo loại tài khoản

Người dùng xem báo cáo bút toán nhật ký theo loại tài khoản để kiểm tra các bút toán phát sinh theo loại tài khoản cụ thể.

1. Người dùng chọn loại tài khoản cần xem trên báo cáo.
2. Hệ thống hiển thị danh sách các bút toán nhật ký tương ứng với loại tài khoản đã chọn.
3. Báo cáo hiển thị các thông tin sau:
   - Ngày ghi sổ: Hệ thống tự điền dựa trên ngày của bút toán nhật ký.
   - Số tham chiếu: Hệ thống tự điền dựa trên số tham chiếu của bút toán nhật ký.
   - Nội dung: Nội dung của bút toán nhật ký.
   - Tài khoản: Tài khoản ghi sổ của bút toán nhật ký.
   - Số tiền: Số tiền của bút toán nhật ký.
   - Bút toán Nợ/Có: Hệ thống hiển thị bút toán Nợ/Có dựa trên tài khoản ghi sổ và số tiền của bút toán nhật ký.

Số liệu minh họa:
- Ngày ghi sổ: 01/01/2024
- Số tham chiếu: INV/2024/001
- Nội dung: Bút toán mẫu
- Tài khoản: Tài khoản lấy từ trường Tài khoản ghi sổ trên bút toán nhật ký
- Số tiền: 1.000.000
- Bút toán Nợ/Có: Hệ thống hiển thị bút toán Nợ/Có dựa trên tài khoản lấy từ trường Tài khoản ghi sổ trên bút toán nhật ký và số tiền 1.000.000.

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
- Chưa xác định [?]
- Chưa xác định [?]
- Chưa xác định [?]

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ hệ thống. Vai trò cụ thể của từng người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/report_l10n_vn_xb_report_account_move_journal_entry.md](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_report_account_move_journal_entry.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
