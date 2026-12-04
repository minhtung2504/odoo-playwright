---
title: Xác nhận đối soát khi nhãn bóc tách không khớp
linh_vuc: Kế toán & Tài chính
loai: wizard
model: account.reconcile.extract.mismatch.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Xác nhận đối soát khi nhãn bóc tách không khớp

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Xác nhận đối soát khi nhãn bóc tách không khớp
- [Ai thao tác](#phân-quyền): Người dùng kế toán có quyền truy cập dữ liệu trích xuất lệch khớp
- [Quy trình](#quy-trình): Chọn chứng từ đối soát có nhãn bóc tách không khớp rồi nhấn nút Validate anyway
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Validate anyway và Cancel
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Xác nhận đối soát khi nhãn bóc tách không khớp: Làm thế nào để hủy bỏ thao tác xác nhận?
Cách hỏi khác: Hủy thao tác xác nhận như thế nào?; Cách bấm Cancel?
Nhấn nút Cancel để đóng cửa sổ hiện tại. Xem mục Cancel.

#### Xác nhận đối soát khi nhãn bóc tách không khớp: Tại sao không thể chỉnh sửa thủ công các trường?
Cách hỏi khác: Tại sao không sửa được?
Thông điệp cảnh báo không thể chỉnh sửa thủ công. Xem mục Sửa và xóa theo trạng thái.

#### Xác nhận đối soát khi nhãn bóc tách không khớp: Trường Dòng sao kê có bắt buộc không?
Cách hỏi khác: Có cần nhập Dòng sao kê không?; Dòng sao kê bắt buộc không?
Trường Dòng sao kê là trường bắt buộc phải nhập. Xem mục Xác nhận đối soát khi nhãn bóc tách không khớp.

#### Xác nhận đối soát khi nhãn bóc tách không khớp: trường Dòng sao kê có bắt buộc không?
Cách hỏi khác: dòng sao kê bắt buộc không, nhập dòng sao kê
Trường Dòng sao kê là trường bắt buộc phải nhập. Xem mục Xác nhận đối soát khi nhãn bóc tách không khớp.

#### Xác nhận đối soát khi nhãn bóc tách không khớp: ai có quyền thực hiện xác nhận đối soát khi nhãn bóc tách không khớp?
Cách hỏi khác: ai được làm, quyền thực hiện
Người dùng thuộc nhóm Người dùng kế toán có quyền đọc, ghi, tạo và xóa đối với dữ liệu trích xuất lệch khớp. Chưa xác định cụ thể ai được chạy nút Validate anyway. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

### Quy trình thực hiện
Nhấn nút Validate anyway để xác nhận đối soát khi nhãn bóc tách không khớp.

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Validate anyway** | - | - |
| - | - | **Cancel** | - | - |

> **Lưu ý:** Hệ thống chưa xác định hành vi của nút **Validate anyway** [?].
> **Lưu ý:** Hệ thống chưa xác định hành vi của nút **Cancel** [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Xác nhận đối soát khi nhãn bóc tách không khớp

1. Chọn chứng từ đối soát có nhãn bóc tách không khớp.
2. Nhấn nút Validate anyway để xác nhận bỏ qua lỗi.
3. Nhấn nút Cancel nếu muốn hủy bỏ thao tác.

Kết quả: Hệ thống ghi nhận việc xác nhận đối soát khi nhãn bóc tách không khớp.

> **Lưu ý:** Trường **Dòng sao kê** là trường bắt buộc phải nhập.

## Kịch bản minh họa

Người dùng thực hiện xác nhận đối soát khi hệ thống cảnh báo sai lệch nhãn bóc tách.

1. Người dùng nhấn nút Validate anyway trên đối soát.
2. Hệ thống bỏ qua cảnh báo sai lệch nhãn bóc tách.
3. Hệ thống thực hiện xác nhận đối soát.
4. Hệ thống sinh đối soát ở trạng thái chưa xác định [?].
5. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Số lượng hàng hóa: 10
- Đơn giá: 100.000
- Tổng tiền: 1.000.000

> **Lưu ý:** Hệ thống chưa xác định hành vi của nút **Validate anyway** [?].
> **Lưu ý:** Hệ thống chưa xác định ai được chạy và điều kiện trước khi thực hiện bước này [?].
> **Lưu ý:** Hệ thống chưa xác định dữ liệu tự lấy và kết quả cụ thể của bước xác nhận [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Dòng sao kê | Statement Line Id | Chọn dòng sao kê ngân hàng. | Tùy chỉnh Xboss |
| Thông điệp cảnh báo | Warning Message | Hiển thị thông điệp cảnh báo. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Dòng sao kê | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Thông điệp cảnh báo | Hệ thống điền | - | - | Không sửa tay |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Validate anyway | luôn hiện | - | Tùy chỉnh Xboss | có |
| Cancel | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Validate anyway
- Kích hoạt: nút Validate anyway trên đối soát
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống bỏ qua cảnh báo sai lệch nhãn bóc tách
  2. Hệ thống thực hiện xác nhận đối soát
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh đối soát ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Xác nhận đối soát khi nhãn bóc tách không khớp
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Đóng cửa sổ hiện tại
- Dữ liệu tự lấy: không có
- Kết quả: không có; không có; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Thông điệp cảnh báo |
| - | Không sửa tay |

Thông điệp cảnh báo không thể chỉnh sửa thủ công.

Chưa xác định [?] điều kiện thêm hoặc xóa chứng từ.

Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| Show Full Accounting Features | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng kế toán có quyền đọc, ghi, tạo và xóa đối với dữ liệu trích xuất lệch khớp.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Đối với hệ thống đa công ty, mẫu dữ liệu này không có trường công ty và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy vượt phân quyền.

Vai trò của người dùng được xác định như sau:
- Người dùng kế toán: Có quyền truy cập dữ liệu trích xuất lệch khớp.
- Người dùng hóa đơn: [?]
- Người dùng chỉ đọc: [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_reconcile_extract_mismatch_wizard.md](../../_tech/ke_toan_tai_chinh/account_reconcile_extract_mismatch_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
