---
title: Mẫu Tài khoản
linh_vuc: Kế toán & Tài chính
loai: cau_hinh
model: account.chart.template
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Mẫu Tài khoản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mẫu Tài khoản dùng để lưu trữ thông tin mẫu.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới và cập nhật thông tin mẫu tài khoản.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Mẫu Tài khoản: Khi nào có thể xóa chứng từ?
Cách hỏi khác: Xóa chứng từ ở trạng thái nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Mẫu Tài khoản: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường tự động điền khi tạo mới?
Hệ thống tự động điền các trường Account Report Print PDF Template, Trial Balance Report Print PDF Template, Account Report Print PDF Header Layout và Account Report Print PDF Footer Layout. Các giá trị này được tính mặc định lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Mẫu Tài khoản: Ai có quyền xem và chỉnh sửa mẫu tài khoản?
Cách hỏi khác: Ai được quyền làm mẫu tài khoản; phân quyền mẫu tài khoản như thế nào
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Mẫu Tài khoản không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới mẫu tài khoản.
- Lưu và cập nhật thông tin mẫu tài khoản.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới mẫu tài khoản.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới mẫu tài khoản

1. Người dùng tạo mới mẫu tài khoản.
2. Người dùng nhập thông tin mẫu tài khoản.
3. Hệ thống lưu thông tin mẫu tài khoản.

Số liệu minh họa:
- Tên mẫu tài khoản: Mẫu 01
- Các trường khác: [?]

Chứng từ được sinh:
- Mẫu tài khoản mới được tạo thành công.

Bút toán:
- Không có bút toán.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Account Report Print PDF Template | Account Report Print PDF Template | Dùng để in báo cáo tài chính ra định dạng PDF. | Tùy chỉnh Xboss |
| Trial Balance Report Print PDF Template | Trial Balance Report Print PDF Template | - | Tùy chỉnh Xboss |
| Account Report Print PDF Header Layout | Account Report Print PDF Header Layout | - | Tùy chỉnh Xboss |
| Account Report Print PDF Footer Layout | Account Report Print PDF Footer Layout | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Account Report Print PDF Template | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Trial Balance Report Print PDF Template | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Account Report Print PDF Header Layout | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Account Report Print PDF Footer Layout | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Account Report Print PDF Template: mặc định tính lúc tạo mới [Code]
- Trial Balance Report Print PDF Template: mặc định tính lúc tạo mới [Code]
- Account Report Print PDF Header Layout: mặc định tính lúc tạo mới [Code]
- Account Report Print PDF Footer Layout: mặc định tính lúc tạo mới [Code]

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Một số chức năng chạy với quyền hệ thống để vượt phân quyền.

Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-068 | Hệ thống cho phép nhiều module cùng ghi đè hàm xử lý việc tải dữ liệu, nhưng chỉ bản ghi đè cuối cùng và các tầng gọi hàm gốc từ bản ghi đè đó mới có hiệu trình lực. | Việc ghi đè chồng chéo có thể gây khó khăn cho việc bảo trì và nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_chart_template.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu trúc kỹ thuật của O tạo đơn hàng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_chart_template.md](../../_tech/ke_toan_tai_chinh/account_chart_template.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
