---
title: wizard.l10n_vn.stock_inout
linh_vuc: Kế toán & Tài chính
loai: wizard
model: wizard.l10n_vn.stock_inout
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# wizard.l10n_vn.stock_inout

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Báo cáo Nhập/Xuất kho
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### wizard.l10n_vn.stock_inout: stock_in_out_report: Làm sao để chọn loại báo cáo?
Cách hỏi khác: Chọn loại báo cáo như thế nào?
Người dùng chọn loại báo cáo tại trường Loại. Hệ thống yêu cầu nhập thông tin tại trường Loại. Xem mục Hướng dẫn thao tác.

#### wizard.l10n_vn.stock_inout: stock_in_out_report: Báo cáo được xuất ra định dạng nào?
Cách hỏi khác: Báo cáo xuất ra file gì?
Báo cáo được xuất dưới dạng tệp PDF. Báo cáo sử dụng định dạng khổ giấy xb_wh_vn_report_paperformat_euro_landscape. Xem mục Báo cáo Nhập/Xuất kho (Stock In/Out).

#### wizard.l10n_vn.stock_inout: stock_inout.l10n_vn: Ai có quyền xem báo cáo này?
Cách hỏi khác: Quyền truy cập báo cáo như thế nào?
Người dùng thuộc nhóm quản trị kho có quyền xem, tạo và chỉnh sửa dữ liệu của mẫu báo cáo nhập xuất kho. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Xem mục Phân quyền.

#### wizard.l10n_vn.stock_inout: stock_inout.l10n_vn: Trường Loại có tự động điền không?
Cách hỏi khác: Trường Loại mặc định là gì?
Trường Type mặc định là In hoặc theo màn hình hoặc nút mở chứng từ. Xem mục Giá trị tự động điền.

#### wizard.l10n_vn.stock_inout: stock_inout.l10n_vn: Báo cáo này xuất ra định dạng gì?
Cách hỏi khác: Báo cáo in ra loại file nào?
Báo cáo sử dụng định dạng khổ giấy xb_wh_vn_report_paperformat_euro_landscape và được xuất dưới dạng tệp PDF. Xem mục Báo cáo Nhập/Xuất kho (Stock In/Out).

## Cấu hình trước khi dùng

Mở chứng từ tại các đường dẫn sau:
- Inventory ‣ Vietnam Legal Reports ‣ Stock-In Report
- Inventory ‣ Vietnam Legal Reports ‣ Stock-Out Report
- Invoicing ‣ Reporting ‣ Stock Reports ‣ Stock-In Report
- Invoicing ‣ Reporting ‣ Stock Reports ‣ Stock-Out Report

Danh mục cần khai báo trước: không có.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

1. Truy cập menu Stock-In Report hoặc Stock-Out Report.
2. Chọn loại báo cáo tại trường Loại.
3. Hệ thống yêu cầu nhập thông tin tại trường Loại.

Kết quả: Hệ thống hiển thị báo cáo dựa trên loại đã chọn.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản nhập/xuất kho qua wizard
Do dữ kiện chưa xác định các bước chính của chức năng và quy trình thực hiện, kịch bản này chưa thể mô tả chi tiết các bước nghiệp vụ.

> **Lưu ý:** Các bước thực hiện và trạng thái của chứng từ chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Type | Type | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Type | Người dùng nhập | mặc định In; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| In | Nhập |
| Out | Xuất |

## Giá trị tự động điền

Lúc tạo mới:
- Type: mặc định In; mặc định theo màn hình hoặc nút mở chứng từ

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

Mức tin cậy: [UI]

### Báo cáo Nhập/Xuất kho (Stock In/Out)

Truy cập và quyền xem
Người dùng truy cập báo cáo từ menu Stock In/Out. Quyền xem báo cáo chưa xác định [?].

Tham số lọc
Báo cáo chưa có tham số lọc cụ thể.

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ các chứng từ Nhập/Xuất kho. Điều kiện chọn dòng chưa xác định [?].

Định dạng và trình bày
Báo cáo sử dụng định dạng khổ giấy xb_wh_vn_report_paperformat_euro_landscape. Báo cáo được xuất dưới dạng tệp PDF.

In ấn và lưu trữ
Báo cáo in ra một tài liệu cho nhiều bản ghi. Ngôn ngữ in chưa xác định [?]. Hệ thống không lưu bản in thành tệp đính kèm.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Tuy nhiên, mẫu dữ liệu hiện tại không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Nhóm quản trị kho kế thừa từ nhóm người dùng kho, nên người dùng thuộc nhóm quản trị kho sẽ có quyền xem, tạo và chỉnh sửa dữ liệu của mẫu báo cáo nhập xuất kho.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/wizard_l10n_vn_stock_inout.md](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_stock_inout.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
