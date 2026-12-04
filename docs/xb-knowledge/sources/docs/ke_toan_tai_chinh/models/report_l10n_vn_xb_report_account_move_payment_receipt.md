---
title: report.l10n_vn_xb.report_account_move_payment_receipt
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: report.l10n_vn_xb.report_account_move_payment_receipt
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# report.l10n_vn_xb.report_account_move_payment_receipt

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Biên lai thanh toán là chứng từ không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo và hiển thị phiếu thu, xác nhận thông tin trên phiếu thu, lưu và gửi dữ liệu phiếu thu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### report.l10n_vn_xb.report_account_move_payment_receipt: Phiếu thu: Làm thế nào để tạo và gửi phiếu thu?
Cách hỏi khác: Các bước thực hiện phiếu thu?
1. Tạo và hiển thị phiếu thu.
2. Xác nhận thông tin trên phiếu thu.
3. Lưu và gửi dữ liệu phiếu thu.
Xem mục Quy trình.

#### report.l10n_vn_xb.report_account_move_payment_receipt: Phiếu thu: Có nút bấm nào trên phiếu thu không?
Cách hỏi khác: Các nút chức năng trên biên lai?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### report.l10n_vn_xb.report_account_move_payment_receipt: Phiếu thu: Tại sao không thể sửa hoặc xóa phiếu thu?
Cách hỏi khác: Điều kiện xóa biên lai?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### report.l10n_vn_xb.report_account_move_payment_receipt: Phiếu thu: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có trường tự động điền không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### report.l10n_vn_xb.report_account_move_payment_receipt: Biên lai thanh toán: Các trường thông tin trên biên lai thanh toán có tự động điền không?
Cách hỏi khác: Biên lai thanh toán tự điền gì; trường tự động điền
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### report.l10n_vn_xb.report_account_move_payment_receipt: Biên lai thanh toán: Biên lai thanh toán có quy tắc chặn nào không?
Cách hỏi khác: Quy tắc chặn biên lai; lỗi khi tạo biên lai
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### report.l10n_vn_xb.report_account_move_payment_receipt: Biên lai thanh toán: Biên lai thanh toán có liên kết sang phân hệ khác không?
Cách hỏi khác: Ghi sổ sang kế toán; liên kết kho
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### report.l10n_vn_xb.report_account_move_payment_receipt: Biên lai thanh toán: Có báo cáo nào liên quan đến biên lai thanh toán không?
Cách hỏi khác: Báo cáo biên lai thanh toán
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### report.l10n_vn_xb.report_account_move_payment_receipt: Biên lai thanh toán: Biên lai thanh toán có công thức tính toán nào không?
Cách hỏi khác: Cách tính biên lai; công thức tính
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo và hiển thị phiếu thu.
2. Xác nhận thông tin trên phiếu thu.
3. Lưu và gửi dữ liệu phiếu thu.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Biên lai thanh toán không chứa thông tin về nút, số chứng từ, trường bắt buộc hoặc menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản nhận tiền mặt từ khách hàng
1. Người dùng tạo phiếu thu mới từ danh sách phiếu thu.
2. Người dùng nhập các thông tin cần thiết trên phiếu thu.
3. Hệ thống tự điền các trường sau:
   - Ngày chứng từ: lấy từ ngày hiện tại.
   - Số chứng từ: lấy từ số tự động của hệ thống.
4. Người dùng nhấn Lưu để lưu và gửi dữ liệu phiếu thu.
5. Hệ thống tạo chứng từ kế toán với các bút toán sau:
   - Nợ: Tài khoản lấy từ trường Tài khoản nhận tiền.
   - Có: Tài khoản lấy từ trường Tài khoản chi trả.
   - Số tiền: Số tiền nhận được (số liệu minh họa: 1.000.000).

### Kịch bản nhận tiền chuyển khoản
1. Người dùng tạo phiếu thu mới.
2. Người dùng nhập thông tin nhận tiền chuyển khoản.
3. Hệ thống tự điền các trường sau:
   - Ngày chứng từ: lấy từ ngày hiện tại.
   - Số chứng từ: lấy từ số tự động của hệ thống.
4. Người dùng nhấn Lưu để lưu và gửi dữ liệu phiếu thu.
5. Hệ thống tạo chứng từ kế toán với các bút toán sau:
   - Nợ: Tài khoản lấy từ trường Tài khoản nhận tiền.
   - Có: Tài khoản lấy từ trường Tài khoản chi trả.
   - Số tiền: Số tiền nhận được (số liệu minh họa: 500.000).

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty. Quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo nghiệp vụ. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/report_l10n_vn_xb_report_account_move_payment_receipt.md](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_report_account_move_payment_receipt.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
