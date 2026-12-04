---
title: Trình gộp hóa đơn
linh_vuc: Kế toán – Mở rộng
loai: wizard
model: account.move.merge.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Trình gộp hóa đơn

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ không có trường trạng thái.
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Nhấn nút Merge Invoices để thực hiện gộp hóa đơn.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Merge Invoices
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Trình gộp hóa đơn: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Những trường nào tự động điền khi tạo mới?; Khi tạo mới hệ thống điền gì?
Hệ thống tự điền các trường Hóa đơn đích, Thông báo lỗi và Bút toán nguồn. Trường Giữ tham chiếu từ các hóa đơn gốc mặc định là True. Xem mục Giá trị tự động điền.

#### Trình gộp hóa đơn: Tại sao không thể chỉnh sửa thông tin khi đang ở trạng thái khóa?
Cách hỏi khác: Tại sao không sửa được dữ liệu?; Tại sao hệ thống khóa không cho sửa?
Các trường Thông báo lỗi và Bút toán nguồn bị khóa khi luôn khóa trên một số màn hình nên không thể chỉnh sửa. Xem mục Sửa và xóa theo trạng thái.

#### Trình gộp hóa đơn: Hệ thống xử lý như thế nào khi thực hiện gộp hóa đơn?
Cách hỏi khác: Quy trình gộp hóa đơn diễn ra thế nào?; Các bước xử lý gộp hóa đơn?
Hệ thống thực hiện gộp các hóa đơn dựa trên Hóa đơn đích và giữ lại tham chiếu theo cấu hình. Kết quả là hệ thống thực hiện gộp hóa đơn và sinh hóa đơn ở trạng thái chưa xác định [?]. Xem mục Nút bấm và chức năng.

#### Trình gộp hóa đơn: Việc xóa chứng từ hoặc thêm dữ liệu được xử lý như thế nào?
Cách hỏi khác: Có xóa được chứng từ không?; Làm sao để thêm dữ liệu?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Trình gộp hóa đơn: Ai có quyền thực hiện gộp hóa đơn?
Cách hỏi khác: Ai được phép gộp hóa đơn; Quyền gộp hóa đơn
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

### Quy trình gộp hóa đơn

Nhấn nút Merge Invoices để thực hiện gộp hóa đơn.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | Merge Invoices | - | Thông báo lỗi [?] |

## Hướng dẫn thao tác

1. Chọn các hóa đơn cần gộp.
2. Nhấn nút Merge Invoices.

Kết quả: Hệ thống hiển thị Thông báo lỗi.

## Kịch bản minh họa

Người dùng thực hiện gộp các hóa đơn từ danh sách hóa đơn đang mở thông qua nút Merge Invoices trên Trình gộp hóa đơn.

1. Người dùng chọn các hóa đơn cần gộp và chọn hóa đơn làm Hóa đơn đích.
2. Hệ thống xác định các hóa đơn được chọn từ danh sách hóa đơn đang mở.
3. Hệ thống thực hiện gộp các hóa đơn dựa trên Hóa đơn đích và giữ lại tham chiếu theo cấu hình.
4. Hệ thống điều hướng người dùng đến giao diện hiển thị hóa đơn sau khi gộp dựa trên loại giao dịch của Hóa đơn đích.

Kết quả:
- Hệ thống thực hiện gộp hóa đơn.
- Hệ thống sinh hóa đơn ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Giả sử gộp 2 hóa đơn có giá trị 1.000.000 VNĐ và 2.000.000 VNĐ.
- Tổng giá trị hóa đơn sau gộp là 3.000.000 VNĐ.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Giữ tham chiếu từ các hóa đơn gốc | Keep references from original invoices | Giữ tham chiếu từ các hóa đơn gốc | Tùy chỉnh Xboss |
| Ngày hóa đơn | Invoice Date | Ngày hóa đơn | Tùy chỉnh Xboss |
| Thông báo lỗi | Error Message | Thông báo lỗi | Tùy chỉnh Xboss |
| Hóa đơn đích | Destination Invoice | Hóa đơn đích | Tùy chỉnh Xboss |
| Bút toán nguồn | Source Journal Entries | Bút toán nguồn | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Giữ tham chiếu từ các hóa đơn gốc | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Ngày hóa đơn | Người dùng nhập | - | - | Luôn sửa được |
| Thông báo lỗi | Người dùng nhập | tự điền lúc tạo mới | - | Khóa khi luôn khóa trên một số màn hình |
| Hóa đơn đích | Người dùng nhập | tự điền lúc tạo mới | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Bút toán nguồn | Người dùng nhập | tự điền lúc tạo mới | - | Khóa khi luôn khóa trên một số màn hình |



## Giá trị tự động điền

Lúc tạo mới:
- Giữ tham chiếu từ các hóa đơn gốc: mặc định True
- Hóa đơn đích: tự điền lúc tạo mới
- Thông báo lỗi: tự điền lúc tạo mới
- Bút toán nguồn: tự điền lúc tạo mới

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Merge Invoices | ẩn khi Thông báo lỗi | - | Tùy chỉnh Xboss | có |

#### Merge Invoices
- Kích hoạt: nút Merge Invoices trên Trình gộp hóa đơn
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định các hóa đơn được chọn từ danh sách hóa đơn đang mở.
  2. Hệ thống thực hiện gộp các hóa đơn dựa trên Hóa đơn đích và giữ lại tham chiếu theo cấu hình.
  3. Hệ thống điều hướng người dùng đến giao diện hiển thị hóa đơn sau khi gộp dựa trên loại giao dịch của hóa đơn đích.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Hệ thống thực hiện gộp hóa đơn; sinh hóa đơn ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Thông báo lỗi | Khóa khi luôn khóa trên một số màn hình | Không thể chỉnh sửa |
| Bút toán nguồn | Khóa khi luôn khóa trên một số màn hình | Không thể chỉnh sửa |

Thông tin chi tiết:
- Việc thêm hoặc xóa dữ liệu chưa xác định [?].
- Việc xóa chứng từ chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò người dùng cơ bản có quyền đọc, ghi, tạo và xóa trên mẫu dữ liệu gộp đơn [Code]. Các quyền hạn khác và quy tắc lọc cụ thể chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_move_merge_wizard.md](../../_tech/ke_toan_tai_chinh/account_move_merge_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
