---
title: account.spread.template.auto
linh_vuc: Kế toán – Tài chính – Phân bổ chi phí/doanh thu
loai: chung_tu
model: account.spread.template.auto
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# account.spread.template.auto

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này dùng để thiết lập mẫu tự động cho các bút toán điều chỉnh.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thiết lập mẫu tự động cho các bút toán điều chỉnh và hệ thống tự động tạo các bút toán dựa trên mẫu đã cấu hình.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### account.spread.template.auto: Mẫu phân bổ: Nhân viên kế toán có quyền xóa mẫu phân bổ không?
Cách hỏi khác: Nhân viên kế toán có quyền xóa không?; Nhân viên kế toán có được xóa mẫu không?
Không. Người dùng thuộc nhóm Nhân viên kế toán chỉ có quyền Đọc.
Xem mục Phân quyền.

#### account.spread.template.auto: quyền hạn sử dụng mẫu phân bổ:
Cách hỏi khác: ai được quyền tạo mẫu; phân quyền mẫu phân bổ
Người dùng thuộc nhóm Quản lý kế toán có quyền Đọc, Ghi, Tạo và Xóa trên mẫu phân bổ chi phí và doanh thu. Người dùng thuộc nhóm Nhân viên kế toán chỉ có quyền Đọc.
Xem mục Phân quyền.

#### account.spread.template.auto: lọc dữ liệu theo công ty:
Cách hỏi khác: xem dữ liệu công ty nào; quy tắc lọc bản ghi
Quy tắc lọc bản ghi áp dụng cho mọi người, cho phép xem dữ liệu của công ty đang chọn hoặc dữ liệu không thuộc về công ty nào.
Xem mục Phân quyền.

#### account.spread.template.auto: các danh mục cần chuẩn bị:
Cách hỏi khác: cần khai báo gì trước; danh mục cần khai báo
Cần khai báo các danh mục: Mẫu phân bổ, Công ty, Product, Tài khoản.
Xem mục Cấu hình trước khi dùng.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.

Các danh mục cần khai báo trước:
* Mẫu phân bổ
* Công ty
* Product
* Tài khoản

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- Thiết lập mẫu tự động cho các bút toán điều chỉnh.
- Hệ thống tự động tạo các bút toán dựa trên mẫu đã cấu hình.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
Chưa xác định [?]

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo bút toán điều chỉnh từ mẫu tự động

Kịch bản này mô tả việc hệ thống tự động tạo các bút toán điều chỉnh dựa trên mẫu đã thiết lập.

1. Thiết lập mẫu tự động cho các bút toán điều chỉnh.
2. Hệ thống tự động tạo các bút toán dựa trên mẫu đã cấu hình.

Số liệu minh họa:
- Số tiền điều chỉnh: 1.000.000
- Tài khoản Nợ: Lấy từ trường Tài khoản Nợ trên mẫu
- Tài khoản Có: Lấy từ trường Tài khoản Có trên mẫu

Các bước thực hiện và trạng thái:
- Chứng từ này không có trường trạng thái.
- Hệ thống tự động tạo các bút toán dựa trên mẫu đã cấu hình.
- Bút toán được ghi nhận với tài khoản Nợ và Có lấy từ các trường cấu hình trên mẫu.

Chứng từ được sinh:
- Bút toán điều chỉnh.

Bút toán Nợ/Có:
- Nợ: Tài khoản lấy từ trường Tài khoản Nợ trên mẫu.
- Có: Tài khoản lấy từ trường Tài khoản Có trên mẫu.

> **Lưu ý:** Các trường hệ thống tự điền và hành vi cụ thể của việc tự động tạo bút toán chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mẫu phân bổ | Spread Template | Chọn mẫu phân bổ tài khoản cho chứng từ. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Tên | Name | Nhập tên chứng từ. | Tùy chỉnh Xboss |
| Product | Product | - | Tùy chỉnh Xboss |
| Tài khoản | Account | Chọn tài khoản kế toán. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mẫu phân bổ | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Mẫu phân bổ | - | Luôn sửa được |
| Tên | Người dùng nhập | mặc định / | Luôn bắt buộc | Luôn sửa được |
| Product | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Tên: mặc định /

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
| Billing Administrator | có | có | có | có |
| Billing | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý kế toán có quyền Đọc, Ghi, Tạo và Xóa trên mẫu phân bổ chi phí và doanh thu. Người dùng thuộc nhóm Nhân viên kế toán chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, cho phép xem dữ liệu của công ty đang chọn hoặc dữ liệu không thuộc về công ty nào. Model có trường công ty và có quy tắc lọc theo công ty. Các quyền truy cập được gộp theo nhóm kế thừa: nhóm Quản lý kế toán kế thừa quyền của nhóm Nhân viên kế toán.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò của từng nhóm người dùng cụ thể chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-134 | Trường Mẫu phân bổ chi phí và doanh thu không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
| HT-KT-135 | Trường Công ty không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md#trường) | Giữ nguyên. |
| HT-KT-136 | Trường Tên không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md#trường) | cần hỏi khách |
| HT-KT-137 | Trường Sản phẩm không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_spread_template_auto.md](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
