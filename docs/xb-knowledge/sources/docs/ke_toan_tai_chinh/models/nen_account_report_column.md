---
title: Cột báo cáo kế toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.report.column
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Cột báo cáo kế toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cột báo cáo kế toán là danh sách các cột báo cáo kế toán.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem danh sách, xem chi tiết, tạo mới và chỉnh sửa cột báo cáo kế toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Cột báo cáo kế toán: Khi nào có thể chỉnh sửa dữ liệu?
Cách hỏi khác: Sửa cột báo cáo kế toán khi nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng trạng thái.

#### Cột báo cáo kế toán: Hệ thống tự động điền gì khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo mới là gì?
Hệ thống mặc định Loại số liệu là monetary và Chế độ In là False.
Xem mục Giá trị tự động điền.

#### Cột báo cáo kế toán có quy định về việc xóa dữ liệu không?
Cách hỏi khác: Có được xóa cột báo cáo kế toán không?; Xóa dữ liệu khi nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Ai có quyền quản lý các cột báo cáo kế toán?
Cách hỏi khác: Ai được quyền tạo và xóa?; Phân quyền cho cột báo cáo kế toán như thế nào?
Nhóm quản lý kế toán có quyền đọc, ghi, tạo và xóa trên mẫu dữ liệu báo cáo. Nhóm chỉ đọc có quyền đọc. Nhóm quản lý kế toán kế thừa quyền từ nhóm hóa đơn.
Xem mục Phân quyền.

#### Cột báo cáo kế toán có liên kết với phân hệ nào không?
Cách hỏi khác: Có gửi dữ liệu sang kho hay kế toán không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

không có

## Quy trình

Cột báo cáo kế toán không có trường trạng thái.

### Các bước chính của chức năng
- Xem danh sách các cột báo cáo kế toán.
- Xem chi tiết thông tin của từng cột báo cáo kế toán.
- Tạo mới cột báo cáo kế toán.
- Chỉnh sửa thông tin cột báo cáo kế toán.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Cột báo cáo kế toán không chứa thông tin về nút, số chứng từ, trường bắt buộc hoặc menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Người dùng tạo mới một cột báo cáo kế toán để quản lý dữ liệu báo cáo.

1. Truy cập danh sách cột báo cáo kế toán và chọn nút Tạo mới.
2. Nhập thông tin cho cột báo cáo kế toán.
3. Hệ thống tự điền các trường sau:
   - Ngày tạo: [?]
   - Người tạo: [?]
4. Nhấn nút Lưu để hoàn tất.

Số liệu minh họa:
- Tên cột báo cáo kế toán: Cột doanh thu 2024
- Số liệu minh họa: 100.000.000

Chứng từ được sinh:
- Cột báo cáo kế toán mới được tạo với trạng thái hoạt động.

Bút toán Nợ/Có:
- Không có bút toán phát sinh.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 8 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Chế độ In | Print Mode | Chọn chế độ in cho chứng từ. | Tùy chỉnh Xboss |
| Account Analytic Plan | Account Analytic Plan | - | Tùy chỉnh Xboss |
| Max column width (px) | Max column width (px) | Thiết lập độ rộng tối đa cho cột. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Chế độ In | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Account Analytic Plan | Người dùng nhập | - | - | Luôn sửa được |
| Max column width (px) | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Loại số liệu: mặc định monetary
- Chế độ In: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Account Analytic Plan: hệ thống điền Nhãn biểu thức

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
| Cột báo cáo kế toán | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu cho Cột báo cáo kế toán.
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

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
| Show Accounting Features - Readonly | có | - | - | - |
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và mẫu dữ liệu có trường công ty. Trong trường hợp này, mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Quy tắc toàn cục yêu cầu tất cả điều kiện phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một điều kiện thỏa mãn. Nhóm quản lý kế toán có quyền đọc, ghi, tạo và xóa trên mẫu dữ liệu báo cáo, trong khi nhóm chỉ đọc có quyền đọc. Nhóm quản lý kế toán kế thừa quyền từ nhóm hóa đơn.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-069 | Trường Chế độ in không xuất hiện trên giao diện người dùng nhưng được sử dụng để lọc dữ liệu trong báo cáo. | Không ảnh hưởng đến tính đúng đắn của dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_column.md#trường) | Giữ nguyên vì đây là trường dữ liệu bổ trợ cho logic xử lý báo cáo. |
| HT-KT-070 | Trường Kế hoạch phân tích tài chính không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_column.md#trường) | Giữ nguyên vì trường này chỉ phục vụ cho logic xử lý nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_report_column.md](../../_tech/ke_toan_tai_chinh/account_report_column.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
