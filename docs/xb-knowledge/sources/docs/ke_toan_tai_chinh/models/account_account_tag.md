---
title: Thẻ Tài khoản
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.account.tag
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Thẻ Tài khoản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Thẻ tài khoản dùng để quản lý thông tin thẻ.
- [Ai thao tác](#phân-quyền): Người dùng kế toán, người dùng chỉ xem, người dùng hóa đơn, người dùng cơ bản.
- [Quy trình](#quy-trình): Tạo mới, xem chi tiết, chỉnh sửa thông tin thẻ tài khoản.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Tạo mới, Lưu
- [Chặn chính](#quy-tắc-chặn): Lưu khi trùng tên và khả năng áp dụng, Lưu khi thẻ đang được sử dụng.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Thẻ Tài khoản: Tại sao hệ thống báo thẻ tài khoản đã tồn tại?
Cách hỏi khác: Lỗi trùng tên thẻ tài khoản; không lưu được thẻ tài khoản
Hệ thống báo lỗi khi cố lưu một thẻ tài khoản có cùng tên và khả năng áp dụng đã tồn tại trong quốc gia đó. Xem mục Quy tắc chặn.

#### Thẻ Tài khoản: Khi nhấn nút Lưu thẻ tài khoản mới thì hệ thống làm gì?
Cách hỏi khác: Lưu thẻ tài khoản thành công không; nút Lưu có tác dụng gì
Hệ thống tạo mới thẻ tài khoản với các thông tin đã nhập. Xem mục Tạo mới.

#### Thẻ Tài khoản: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Giá trị mặc định khi tạo thẻ tài khoản; trường tự động điền
Hệ thống tự động điền Khả năng áp dụng là Tài khoản và Đang hoạt động là True. Xem mục Giá trị tự động điền.

#### Thẻ Tài khoản: Có thể chỉnh sửa thẻ tài khoản khi nó bị khóa không?
Cách hỏi khác: Chỉnh sửa thẻ tài khoản bị khóa; sửa thẻ tài khoản khi bị khóa
Không thể chỉnh sửa khi trạng thái bị khóa trên một số màn hình. Xem mục Sửa và xóa theo trạng thái.

#### Thẻ Tài khoản: Làm thế nào để tạo mới thẻ tài khoản?
Cách hỏi khác: Các bước tạo thẻ tài khoản; cách tạo thẻ tài khoản mới
Truy cập menu Tài khoản, nhấn nút Tạo mới, nhập thông tin vào các trường Tên thẻ và Khả năng áp dụng, sau đó nhấn nút Lưu. Xem mục Tạo mới.

#### Thẻ Tài khoản: Trường Đang hoạt động mặc định là gì?
Cách hỏi khác: mặc định trường đang hoạt động; khi tạo mới đang hoạt động là gì
Khi tạo mới thẻ tài khoản, trường Đang hoạt động mặc định là True.
Xem mục Giá trị tự động điền.

#### Thẻ Tài khoản: Ai có quyền xóa thẻ tài khoản?
Cách hỏi khác: quyền xóa thẻ tài khoản; ai được xóa thẻ tài khoản
Vai trò người dùng kế toán có quyền đọc, ghi, tạo và xóa trên thẻ tài khoản.
Xem mục Phân quyền.

#### Thẻ Tài khoản: Vai trò chỉ xem có quyền gì?
Cách hỏi khác: quyền của vai trò chỉ xem; vai trò chỉ xem được làm gì
Vai trò chỉ xem có quyền đọc thẻ tài khoản.
Xem mục Phân quyền.

#### Thẻ Tài khoản: Vai trò hóa đơn có quyền gì?
Cách hỏi khác: quyền của vai trò hóa đơn; vai trò hóa đơn được làm gì
Vai trò hóa đơn có quyền đọc thẻ tài khoản.
Xem mục Phân quyền.

#### Thẻ Tài khoản: Vai trò người dùng cơ bản có quyền gì?
Cách hỏi khác: quyền của người dùng cơ bản; vai trò người dùng cơ bản được làm gì
Vai trò người dùng cơ bản có quyền đọc thẻ tài khoản.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Truy cập vào menu Kế toán ‣ Cấu hình ‣ Thiết lập để thực hiện các thiết lập ban đầu.

Người dùng cần khai báo các danh mục sau:
- Quốc gia

Không có tham số cần bật.

Không có quy định về cách cấp số chứng từ.

## Quy trình

Thẻ Tài khoản không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới thẻ tài khoản.
- Xem chi tiết thông tin thẻ tài khoản.
- Chỉnh sửa thông tin thẻ tài khoản.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Tài khoản.
2. Nhấn nút Tạo mới.
3. Nhập thông tin vào các trường:
   - Tên thẻ
   - Khả năng áp dụng
4. Nhấn nút Lưu.
Kết quả: Hệ thống tạo mới thẻ tài khoản với các thông tin đã nhập.

## Kịch bản minh họa

Thẻ Tài khoản không có trường trạng thái và không có công thức tính riêng.

#### Kịch bản tạo mới Thẻ Tài khoản
1. Truy cập menu Thẻ Tài khoản và chọn tạo mới.
2. Nhập các thông tin cần thiết vào các trường tương ứng.
3. Hệ thống tự điền các trường chưa xác định [?].
4. Lưu thông tin để hoàn tất tạo mới.
5. Xem chi tiết thông tin thẻ tài khoản sau khi lưu.
6. Chỉnh sửa thông tin thẻ tài khoản khi cần thiết.

#### Kịch bản chỉnh sửa Thẻ Tài khoản
1. Chọn Thẻ Tài khoản cần chỉnh sửa từ danh sách.
2. Xem chi tiết thông tin hiện tại của thẻ.
3. Thực hiện chỉnh sửa các thông tin cần thiết.
4. Lưu thay đổi.

Lưu ý:
Hệ thống không phát sinh sang phân hệ khác trong quy trình này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (7 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên thẻ | Tag Name | Tên thẻ | Chuẩn Odoo |
| Khả năng áp dụng | Applicability | Khả năng áp dụng | Chuẩn bị ghi đè |
| Đang hoạt động | Active | Đang hoạt động | Chuẩn Odoo |
| Phủ định số dư thuế | Negate Tax Balance | Phủ định số dư thuế | Chuẩn Odoo |
| Quốc gia | Country | Quốc gia | Chuẩn Odoo |
| Mã | Code | Mã | Tùy chỉnh Xboss |
| Cấp tài khoản | Level | Cấp tài khoản | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên thẻ | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Khả năng áp dụng | Người dùng nhập | mặc định Tài khoản | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Phủ định số dư thuế | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Quốc gia | Người dùng nhập | - | - | Luôn sửa được |
| Mã | Người dùng nhập | - | - | Luôn sửa được |
| Cấp tài khoản | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Khả năng áp dụng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tài khoản | - |
| Thuế | - |
| Sản phẩm | - |
| Cấp tài khoản | - |

## Giá trị tự động điền

Lúc tạo mới:
- Khả năng áp dụng: mặc định Tài khoản
- Đang hoạt động: mặc định True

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
| Lưu | "You cannot delete this account tag (%s), it is used on the chart of account definition." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A tag with the same name and applicability already exists in this country." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Phủ định số dư thuế | Khóa khi luôn khóa trên một số màn hình | Không thể chỉnh sửa |
| - | - | - |

Chi tiết điều kiện:
- Phủ định số dư thuế: Không thể chỉnh sửa khi trạng thái bị khóa trên một số màn hình [?].
- Xóa chứng từ: Chưa xác định [?].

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
| user | có | - | - | - |
| Show Full Accounting Features | có | có | có | có |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | - | - | - |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Hiện tại, mẫu dữ liệu không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Các quy tắc lọc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các quy tắc. Các trường, nút và menu sẽ bị ẩn dựa trên nhóm quyền của người dùng. Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết.

Vai trò người dùng kế toán có quyền đọc, ghi, tạo và xóa trên thẻ tài khoản. Vai trò chỉ xem có quyền đọc thẻ tài khoản. Vai trò hóa đơn có quyền đọc thẻ tài khoản. Vai trò người dùng cơ bản có quyền đọc thẻ tài khoản.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-050 | Trường Mã không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_account_tag.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_account_tag.md](../../_tech/ke_toan_tai_chinh/account_account_tag.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
