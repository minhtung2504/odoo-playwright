---
title: Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán
linh_vuc: -
loai: chung_tu
model: payment.provider.supported.currency.map
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới bản ghi Ánh xạ tiền tệ và cập nhật thông tin ánh xạ giữa các loại tiền tệ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu báo Currency must be Unique per provider! Please specify another currency.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Làm thế nào để tạo mới bản ghi Ánh xạ tiền tệ?
Cách hỏi khác: -
Nhấn nút Tạo, nhập các thông tin bắt buộc và nhấn nút Lưu. Hệ thống sẽ tạo mới bản ghi Ánh xạ tiền tệ.
Xem mục Tạo mới.

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Các trường bắt buộc khi tạo mới là gì?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Tạo mới.

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: -
Hệ thống không tự động điền giá trị nào ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Làm thế nào để sửa hoặc xóa bản ghi?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Ai có quyền quản lý dữ liệu ánh xạ tiền tệ?
Cách hỏi khác: -
Ai được quyền quản lý; Ai có quyền chỉnh sửa
Quản lý kế toán có quyền xem, tạo, sửa và xóa mẫu dữ liệu. Các nhóm người dùng như Người dùng nội bộ, Cổng thông tin và Công chúng có quyền xem mẫu dữ liệu. Xem mục Phân quyền.

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Hệ thống có cho phép xóa chứng từ ánh xạ tiền tệ không?
Cách hỏi khác: -
Có thể xóa chứng từ không; Cách xóa chứng từ
Chưa đủ dữ liệu trong tài liệu. Xem mục Sửa và xóa theo trạng thái.

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Hệ thống có báo lỗi gì khi lưu chứng từ ánh xạ tiền tệ không?
Cách hỏi khác: -
Có báo lỗi gì khi lưu không; Lỗi khi lưu
Hệ thống báo "Currency must be Unique per provider! Please specify another currency." khi lưu nếu vi phạm ràng buộc cơ sở dữ liệu. Xem mục Quy tắc chặn.

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Chứng từ này có liên kết sang phân hệ nào không?
Cách hỏi khác: -
Có liên kết sang phân hệ nào không; Có gửi dữ liệu sang phân hệ khác không
Chưa đủ dữ liệu trong tài liệu. Xem mục Liên kết phân hệ khác.

#### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán: Báo cáo liên quan đến ánh xạ tiền tệ lấy từ đâu?
Cách hỏi khác: -
Báo cáo liên quan lấy từ đâu; Xem báo cáo nào
Chưa đủ dữ liệu trong tài liệu. Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
* Tổ chức thanh toán
* Tiền tệ được hỗ trợ
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới bản ghi Ánh xạ tiền tệ.
2. Cập nhật thông tin ánh xạ giữa các loại tiền tệ.
3. Lưu và sử dụng dữ liệu ánh xạ cho các giao dịch liên quan đến NCC dịch vụ thanh toán.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Ánh xạ tiền tệ.
2. Nhấn nút Tạo.
3. Nhập các thông tin bắt buộc.
4. Nhấn nút Lưu.

Kết quả: Hệ thống tạo mới bản ghi Ánh xạ tiền tệ.

> **Lưu ý:** Các trường bắt buộc chưa được xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản ánh xạ tiền tệ cơ bản
Người dùng tạo mới bản ghi Ánh xạ tiền tệ để thiết lập quy tắc chuyển đổi giữa các loại tiền tệ khi làm việc với NCC dịch vụ thanh toán.

1. Người dùng chọn loại tiền tệ nguồn và loại tiền tệ đích.
2. Người dùng nhập thông tin ánh xạ giữa các loại tiền tệ.
3. Hệ thống lưu dữ liệu ánh xạ.
4. Hệ thống sử dụng dữ liệu này cho các giao dịch liên quan đến NCC dịch vụ thanh toán.

Chứng từ được sinh: Bản ghi Ánh xạ tiền tệ.
Bút toán: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tổ chức thanh toán | Provider | Chọn tổ chức cung cấp dịch vụ thanh toán. | Tùy chỉnh Xboss |
| Tiền tệ được hỗ trợ | Supported Currency | Chọn loại tiền tệ được hỗ trợ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tổ chức thanh toán | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tiền tệ được hỗ trợ | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |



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

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "Currency must be Unique per provider! Please specify another currency." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |

| Hành động | Trạng thái |
| :--- | :--- |
| Xóa chứng từ | Chưa xác định [?] |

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
| Public | có | - | - | - |
| Portal | có | - | - | - |
| user | có | - | - | - |
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Hiện tại, mẫu dữ liệu không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các nhóm. Các nhóm người dùng như Người dùng nội bộ, Cổng thông tin và Công chúng có quyền xem mẫu dữ liệu. Quản lý kế toán có quyền xem, tạo, sửa và xóa mẫu dữ liệu.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò của từng nhóm người dùng đối với các chức năng cụ thể chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-181 | Trường Provider không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payment_provider_supported_currency_map.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc logic xử lý ngầm. |
| HT-KT-182 | Trường Loại tiền tệ được định nghĩa nhưng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để tính toán và hiển thị tên hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payment_provider_supported_currency_map.md#trường) | Giữ nguyên vì trường này cần thiết cho việc tính toán và hiển thị tên hiển thị. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/payment_provider_supported_currency_map.md](../../_tech/ke_toan_tai_chinh/payment_provider_supported_currency_map.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
