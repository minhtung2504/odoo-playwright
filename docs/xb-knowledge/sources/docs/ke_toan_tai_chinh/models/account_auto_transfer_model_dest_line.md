---
title: Dòng đích của Mô hình kết chuyển tài khoản tự động
linh_vuc: Kế toán – Kết chuyển tự động
loai: chung_tu
model: account.auto.transfer.model.dest.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Dòng đích của Mô hình kết chuyển tài khoản tự động

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Dòng đích của Mô hình kết chuyển tài khoản tự động: Tại sao hệ thống báo lỗi khi nhập giá trị âm cho Phần trăm hoặc Số tiền?
Cách hỏi khác: Tại sao không cho nhập số âm?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Dòng đích của Mô hình kết chuyển tài khoản tự động: Tại sao hệ thống báo lỗi khi nhập Phần trăm lớn hơn 100%?
Cách hỏi khác: Tại sao không cho nhập quá 100%?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Dòng đích của Mô hình kết chuyển tài khoản tự động: Ai có quyền thực hiện các thao tác trên Dòng đích chuyển khoản tự động?
Cách hỏi khác: Ai được phép tạo hoặc sửa dòng này?; Quyền hạn của nhóm kế toán là gì?
Nhóm Người dùng kế toán có quyền Đọc, Ghi, Tạo, Xóa. Nhóm Chỉ xem kế toán có quyền Đọc. Xem mục Phân quyền.

#### Dòng đích của Mô hình kết chuyển tài khoản tự động: Hệ thống có quy định gì về việc nhập Phần trăm và Số tiền không?
Cách hỏi khác: Làm sao để nhập Phần trăm và Số tiền đúng quy định?; Lưu ý gì khi nhập Phần trăm?
Hệ thống yêu cầu chỉ được thiết lập một trong hai trường Phần trăm hoặc Số tiền. Giá trị nhập vào phải là số dương và Phần trăm không được lớn hơn 100%. Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Mô hình kết chuyển tự động
- Công ty
- Tiền tệ
- Tài khoản Đích
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Dòng đích của Mô hình kết chuyển tài khoản tự động không có trường trạng thái.

Các bước chính của chức năng:
1. Hệ thống thực hiện kết chuyển tài khoản tự động dựa trên cấu hình của Mô hình kết chuyển tài khoản.
2. Các bước thực hiện cụ thể chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].

Kết quả: Hệ thống tạo mới dòng đích của Mô hình kết chuyển tài khoản tự động.

## Kịch bản minh họa

Dòng đích của Mô hình kết chuyển tài khoản tự động không có trường trạng thái.

### Kịch bản thực hiện kết chuyển

Hệ thống thực hiện kết chuyển tài khoản tự động dựa trên cấu hình của Mô hình kết chuyển tài khoản. Các bước thực hiện cụ thể chưa xác định [?].

Số liệu minh họa:
- Số dư tài khoản cần kết chuyển: 1.000.000 VNĐ.
- Số dư tài khoản nhận kết chuyển: 0 VNĐ.

Các bước thực hiện:
1. Hệ thống thực hiện kết chuyển tài khoản tự động dựa trên cấu hình của Mô hình kết chuyển tài khoản.
2. Các bước thực hiện cụ thể chưa xác định [?].

Chứng từ được sinh:
- Hệ thống sinh chứng từ kết chuyển.

Bút toán:
- Nợ: Tài khoản lấy từ trường cấu hình của Mô hình kết chuyển tài khoản.
- Có: Tài khoản lấy từ trường cấu hình của Mô hình kết chuyển tài khoản.
- Số tiền: 1.000.000 VNĐ.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (10 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trình tự | Sequence | Số thứ tự của bản ghi. | Tùy chỉnh Xboss |
| Mô hình kết chuyển tự động | Auto Transfer Model Id | Chọn mô hình kết chuyển tự động. | Tùy chỉnh Xboss |
| Công ty | Company Id | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Tiền tệ | Company Currency Id | Nhận diện loại tiền tệ. | Tùy chỉnh Xboss |
| Tài khoản Đích | Destination Account | Chọn tài khoản đích cho kết chuyển. | Tùy chỉnh Xboss |
| Phần trăm | Percentage | Phần trăm số tiền cần kết chuyển. | Tùy chỉnh Xboss |
| Số tiền | Amount | Số tiền cố định cần kết chuyển. | Tùy chỉnh Xboss |
| Bộ lọc Tài khoản Phân tích | Analytic Account Filter | Chọn bộ lọc tài khoản phân tích. | Tùy chỉnh Xboss |
| Bộ lọc đối tác | Partner Filter | Nhận diện bộ lọc đối tác. | Tùy chỉnh Xboss |
| Phương thức kết chuyển | Forward Type | Chọn phương thức kết chuyển. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Mô hình kết chuyển tự động | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Mô hình kết chuyển tự động | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Tài khoản Đích | Người dùng nhập | - | - | Luôn sửa được |
| Phần trăm | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Số tiền | Người dùng nhập | - | - | Luôn sửa được |
| Bộ lọc Tài khoản Phân tích | Người dùng nhập | - | - | Luôn sửa được |
| Bộ lọc đối tác | Người dùng nhập | - | - | Luôn sửa được |
| Phương thức kết chuyển | Tự lấy | lấy từ Mô hình kết chuyển tự động | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Phần trăm: mặc định 1

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Phần trăm, Số tiền | "One and only one of the two fields 'Percentage' and 'Amount' should be set!" | [?] |
| Lưu thay đổi Phần trăm, Số tiền | "You must set 'Percentage' or 'Amount' to allocate!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The percentage or amount must be positive." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The percentage must not be greater than 100%" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

Thêm và xóa
Chưa xác định [?]

Xóa chứng từ
Chưa xác định [?]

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
| Show Accounting Features - Readonly | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ các nhóm người dùng; người dùng cần thỏa mãn đồng thời các quy tắc toàn cục nhưng chỉ cần thỏa mãn một trong các quy tắc nhóm.

Nhóm Người dùng kế toán có quyền Đọc, Ghi, Tạo, Xóa đối với Dòng đích chuyển khoản tự động. Nhóm Chỉ xem kế toán có quyền Đọc đối với Dòng đích chuyển khoản tự động. Các quyền này được kế thừa qua các nhóm: Người dùng kế toán bao gồm nhóm Hóa đơn kế toán và Chỉ xem kế toán; Chỉ xem kế toán bao gồm nhóm Người dùng.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò cụ thể của từng người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-112 | Trường Thứ tự không xuất hiện trên bất kỳ giao diện nào. | Ảnh hưởng thấp vì đây là trường dữ liệu bổ trợ cho hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_dest_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho việc sắp xếp dữ liệu nội bộ. |
| HT-KT-113 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_dest_line.md#trường) | Giữ nguyên vì trường này được thiết lập để tự động cập nhật từ trường Công ty của mô hình chuyển đổi tự động. |
| HT-KT-114 | Trường Tiền tệ công ty không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để định nghĩa giá trị cho trường Số tiền. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_dest_line.md#trường) | Giữ nguyên vì trường này là trường liên quan và cần thiết để tính toán giá trị tiền tệ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_auto_transfer_model_dest_line.md](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_dest_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
