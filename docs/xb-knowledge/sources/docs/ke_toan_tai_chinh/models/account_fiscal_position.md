---
title: Vị trí tài chính
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.fiscal.position
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Vị trí tài chính

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Vị trí tài chính là danh mục cần khai báo trước gồm Công ty và Quốc gia của công ty.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản lý kế toán có quyền Đọc, Ghi, tạo và Xóa trên Vị trí tài chính.
- [Quy trình](#quy-trình): Người dùng tạo mới vị trí tài chính bằng cách nhấn nút here và nhập thông tin bắt buộc.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút here kiểm tra quyền quản trị kế toán và khởi tạo các loại thuế nước ngoài dựa trên quốc gia.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Phạm vi mã bưu điện hoặc khi tạo vị trí tài chính với quốc gia ngoài nhóm.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Vị trí tài chính: Tại sao không thể lưu thay đổi Phạm vi mã bưu điện?
Cách hỏi khác: Lỗi Zip Range là gì?; Tại sao báo lỗi Zip Range?
Hệ thống yêu cầu cấu hình cả giá trị Từ và Đến cho phạm vi mã bưu điện, đồng thời giá trị Đến phải lớn hơn giá trị Từ.
Xem mục Quy tắc chặn.

#### Vị trí tài chính: Tại sao hệ thống báo lỗi khi lưu thay đổi Quốc gia hoặc Nhóm quốc gia?
Cách hỏi khác: Tại sao không lưu được Quốc gia?; Lỗi Fiscal Position với Foreign VAT là gì?
Hệ thống báo lỗi nếu một vị trí tài chính với thuế VAT nước ngoài đã tồn tại trong khu vực này.
Xem mục Quy tắc chặn.

#### Vị trí tài chính: Tại sao không thể tạo vị trí tài chính với quốc gia ngoài nhóm đã chọn?
Cách hỏi khác: Lỗi Country Group là gì?; Tại sao không chọn được quốc gia ngoài nhóm?
Hệ thống báo lỗi nếu cố gắng tạo vị trí tài chính với quốc gia nằm ngoài nhóm quốc gia đã chọn.
Xem mục Quy tắc chặn.

#### Vị trí tài chính: Tại sao hệ thống báo lỗi khi bấm nút here?
Cách hỏi khác: Tại sao không bấm được nút here?; Lỗi quyền quản trị kế toán là gì?
Hệ thống báo lỗi "Only Accounting managers can create foreign taxes." nếu người dùng không có quyền quản trị kế toán.
Xem mục Quy tắc chặn.

#### Vị trí tài chính: Hệ thống tự động điền những thông tin nào khi đổi Quốc gia?
Cách hỏi khác: Đổi Quốc gia thì hiện ra gì?; Khi chọn Quốc gia hệ thống điền gì?
Hệ thống tự động điền Phạm vi mã bưu điện từ, Phạm vi mã bưu điện đến, Tỉnh thành/Bang và States Count.
Xem mục Giá trị tự động điền.

#### Vị trí tài chính: Có thể chỉnh sửa trường Công ty sau khi lưu không?
Cách hỏi khác: Có sửa được Công ty không?; Trường Công ty có cho sửa không?
Không thể chỉnh sửa trường Công ty.
Xem mục Sửa và xóa theo trạng thái.

#### Vị trí tài chính: Khi chọn Quốc gia hệ thống điền những trường nào?
Cách hỏi khác: Đổi Quốc gia thì hiện ra gì?; Quốc gia tự điền gì?
Hệ thống tự điền Phạm vi mã bưu điện từ, Phạm vi mã bưu điện đến, Tỉnh thành/Bang và States Count khi đổi Quốc gia. Xem mục Giá trị tự động điền.

#### Vị trí tài chính: Khi chọn Nhóm quốc gia hệ thống điền những trường nào?
Cách hỏi khác: Nhóm quốc gia tự điền gì?; Đổi Nhóm quốc gia thì hiện ra gì?
Hệ thống tự điền Phạm vi mã bưu điện từ, Phạm vi mã bưu điện đến và Tỉnh thành/Bang khi đổi Nhóm quốc gia. Xem mục Giá trị tự động điền.

#### Vị trí tài chính: Ai có quyền thực hiện các thao tác trên Vị trí tài chính?
Cách hỏi khác: Ai được phép chỉnh sửa vị trí tài chính?; Phân quyền cho vị trí tài chính như thế nào?
Người dùng thuộc nhóm Quản lý kế toán có quyền Đọc, Ghi, Tạo và Xóa trên Vị trí tài chính. Người dùng cơ bản chỉ có quyền Đọc. Xem mục Phân quyền.

#### Vị trí tài chính: Trường Công ty có thể chỉnh sửa sau khi lưu không?
Cách hỏi khác: Có sửa được trường Công ty không?; Công ty có cho phép sửa không?
Trường Công ty không thể chỉnh sửa sau khi đã lưu. Xem mục Sửa và xóa theo trạng thái.

#### Vị trí tài chính: Nút here yêu cầu quyền gì để thực hiện?
Cách hỏi khác: Ai được chạy nút here?; Nút here yêu cầu quyền gì?
Hệ thống kiểm tra quyền quản trị kế toán. Nếu không có quyền, hệ thống báo "Only Accounting managers can create foreign taxes." Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Configuration ‣ Accounting ‣ Fiscal Positions.

Các danh mục cần khai báo trước:
- Công ty
- Quốc gia của công ty
- Quốc gia
- Nhóm quốc gia

Các trường bắt buộc khi thiết lập:
- Vị trí tài chính
- Công ty

Cách cấp số chứng từ: không có.

## Quy trình

Vị trí tài chính không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới vị trí tài chính.
2. Nhấn nút here để thực hiện hành động liên quan đến vị trí tài chính.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn nút here.
2. Nhập thông tin vào các trường bắt buộc: Vị trí tài chính và Công ty.
3. Lưu chứng từ.
Kết quả: Hệ thống tạo mới chứng từ Vị trí tài chính với các thông tin bắt buộc đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản khởi tạo loại thuế nước ngoài

Vị trí tài chính không có trường trạng thái. Người dùng thực hiện các bước sau để khởi tạo loại thuế nước ngoài:

1. Tạo mới vị trí tài chính.
2. Nhấn nút here.

Hệ thống thực hiện các bước xử lý sau:
1. Kiểm tra quyền quản trị kế toán. Nếu không có quyền, hệ thống báo "Only Accounting managers can create foreign taxes."
2. Xác định mẫu biểu mẫu dựa trên quốc gia.
3. Kiểm tra module bản địa hóa tương ứng. Nếu chưa cài đặt, hệ thống tự động cài đặt module bản địa hóa.
4. Hệ thống khởi tạo các loại thuế nước ngoài dựa trên quốc gia và công ty.

Kết quả:
- Hệ thống sinh chứng từ ở trạng thái chưa xác định [?].
- Bút toán Nợ/Có được ghi theo trường cấu hình.

> **Lưu ý:** Hệ thống không cho phép hoàn tác hành động này.

Các thông tin sau chưa xác định [?]:
- Người được phép thực hiện hành động.
- Điều kiện trước khi thực hiện hành động.
- Dữ liệu hệ thống tự lấy.
- Kết quả cụ thể sau khi thực hiện.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (20 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số thứ tự | Sequence | - | Chuẩn Odoo |
| Vị trí tài chính | Fiscal Position | - | Chuẩn Odoo |
| Đang hoạt động | Active | By unchecking the active field, you may hide a fiscal position without deleting it. | Chuẩn Odoo |
| Công ty | Company | - | Chuẩn Odoo |
| Mapping tài khoản | Account Mapping | - | Chuẩn Odoo |
| Mapping thuế | Tax Mapping | - | Chuẩn Odoo |
| Ghi chú | Notes | Legal mentions that have to be printed on the invoices. | Chuẩn Odoo |
| Nhận diện tự động | Detect Automatically | Apply tax & account mappings on invoices automatically if the matching criterias (VAT/Country) are met. | Chuẩn Odoo |
| Phải có thuế GTGT | VAT required | Apply only if partner has a VAT number. | Chuẩn Odoo |
| Quốc gia của công ty | Company Country | - | Chuẩn Odoo |
| Mã tài chính quốc gia của công ty | Company Fiscal Country Code | - | Chuẩn Odoo |
| Quốc gia | Country | Apply only if delivery country matches. | Chuẩn Odoo |
| Nhóm quốc gia | Country Group | Apply only if delivery country matches the group. | Chuẩn Odoo |
| Tỉnh thành/Bang | Federal States | - | Chuẩn Odoo |
| Phạm vi mã bưu điện từ | Zip Range From | - | Chuẩn Odoo |
| Phạm vi mã bưu điện đến | Zip Range To | - | Chuẩn Odoo |
| States Count | States Count | - | Chuẩn Odoo |
| Mã số thuế nước ngoài | Foreign Tax ID | The tax ID of your company in the region mapped by this fiscal position. | Chuẩn Odoo |
| Chế độ header thuế GTGT nước ngoài | Foreign Vat Header Mode | - | Chuẩn Odoo |
| Áp dụng cho | Apply For | If selected, this fiscal position only applies to a partner who is a person or company. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số thứ tự | Người dùng nhập | - | - | Luôn sửa được |
| Vị trí tài chính | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Mapping tài khoản | Người dùng nhập | - | - | Luôn sửa được |
| Mapping thuế | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| Nhận diện tự động | Người dùng nhập | - | - | Luôn sửa được |
| Phải có thuế GTGT | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia của công ty | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Mã tài chính quốc gia của công ty | Tự lấy | lấy từ Quốc gia của công ty | - | Luôn sửa được |
| Quốc gia | Người dùng nhập | - | Khi Mã số thuế nước ngoài và không Nhóm quốc gia | Luôn sửa được |
| Nhóm quốc gia | Người dùng nhập | - | Khi Mã số thuế nước ngoài và không Quốc gia | Luôn sửa được |
| Tỉnh thành/Bang | Người dùng nhập | điền khi đổi Quốc gia; điền khi đổi Nhóm quốc gia | - | Luôn sửa được |
| Phạm vi mã bưu điện từ | Người dùng nhập | gán thêm khi lưu mới; điền khi đổi Quốc gia; điền khi đổi Nhóm quốc gia | - | Luôn sửa được |
| Phạm vi mã bưu điện đến | Người dùng nhập | gán thêm khi lưu mới; điền khi đổi Quốc gia; điền khi đổi Nhóm quốc gia | - | Luôn sửa được |
| States Count | Tự tính | điền khi đổi Quốc gia; tự tính | - | Luôn sửa được |
| Mã số thuế nước ngoài | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ header thuế GTGT nước ngoài | Tự tính | tự tính từ Mã số thuế nước ngoài, Quốc gia | - | Luôn sửa được |
| Áp dụng cho | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Chế độ header thuế GTGT nước ngoài:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã tìm thấy mẫu | Đã tìm thấy mẫu |
| Không có mẫu | Không có mẫu |

Giá trị của Áp dụng cho:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cá nhân | - |
| Công ty | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]

Khi chọn hoặc đổi trường trên form:
- Khi đổi Quốc gia: hệ thống điền Phạm vi mã bưu điện từ, Phạm vi mã bưu điện đến, Tỉnh thành/Bang, States Count
- Khi đổi Nhóm quốc gia: hệ thống điền Phạm vi mã bưu điện từ, Phạm vi mã bưu điện đến, Tỉnh thành/Bang

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Phạm vi mã bưu điện từ (gán thêm khi lưu mới), Phạm vi mã bưu điện đến (gán thêm khi lưu mới)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| here | luôn hiện | - | Chuẩn Odoo | có |

#### here
- Kích hoạt: nút here trên Vị trí tài chính
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền quản trị kế toán. Nếu không có quyền, hệ thống báo "Only Accounting managers can create foreign taxes."
  2. Hệ thống xác định mẫu biểu mẫu dựa trên quốc gia.
  3. Hệ thống kiểm tra module bản địa hóa tương ứng. Nếu chưa cài đặt, hệ thống tự động cài đặt module bản địa hóa.
  4. Hệ thống khởi tạo các loại thuế nước ngoài dựa trên quốc gia và công ty.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Phạm vi mã bưu điện từ, Phạm vi mã bưu điện đến | "Invalid "Zip Range", You have to configure both "From" and "To" values for the zip range and "To" should be greater than "From"." | [?] |
| Lưu thay đổi Quốc gia, Nhóm quốc gia, Tỉnh thành/Bang, Mã số thuế nước ngoài | "A fiscal position with a foreign VAT already exists in this region." | [?] |
| Lưu thay đổi Quốc gia, Nhóm quốc gia, Tỉnh thành/Bang, Mã số thuế nước ngoài | "You cannot create a fiscal position with a country outside of the selected country group." | [?] |
| Lưu thay đổi Quốc gia, Nhóm quốc gia, Tỉnh thành/Bang, Mã số thuế nước ngoài | "The country code of the foreign VAT number does not match any country in the group." | [?] |
| Lưu thay đổi Quốc gia, Nhóm quốc gia, Tỉnh thành/Bang, Mã số thuế nước ngoài | "You cannot create a fiscal position with a foreign VAT within your fiscal country without assigning it a state." | [?] |
| Bấm nút here | "Only Accounting managers can create foreign taxes." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | Không sửa tay | Không thể chỉnh sửa |
| - | - | - |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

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
| user | có | - | - | - |

Mức tin cậy: [Code]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý kế toán có quyền Đọc, Ghi, Tạo và Xóa trên Vị trí tài chính. Người dùng cơ bản chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Hệ thống kiểm tra quyền dựa trên trường Công ty trên Vị trí tài chính.

Các quyền được gộp từ quyền của nhóm và các nhóm kế thừa. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo nghiệp vụ.

Vai trò Quản lý kế toán có quyền thực hiện các thao tác trên Vị trí tài chính [?]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Mapping tài khoản | Danh sách dòng con của chứng từ | Tài khoản khớp trong vị thế tài chính |
| Mapping thuế | Danh sách dòng con của chứng từ | Mapping thuế của vị trí tài chính |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_fiscal_position.md](../../_tech/ke_toan_tai_chinh/account_fiscal_position.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
