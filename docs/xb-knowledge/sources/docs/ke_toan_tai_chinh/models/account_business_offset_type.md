---
title: Loại bù trừ công nợ
linh_vuc: Kế toán – Bù trừ công nợ
loai: chung_tu
model: account.business.offset.type
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Loại bù trừ công nợ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Loại bù trừ công nợ là cấu hình cho các loại bù trừ công nợ.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới loại bù trừ công nợ và xác nhận thông tin cấu hình.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Lưu thay đổi kiểm tra và ngăn chặn việc chỉnh sửa các trường cấu hình khóa khi loại chứng từ đã được sử dụng.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Loại bù trừ công nợ: Tại sao không thể chỉnh sửa các trường cấu hình khi loại chứng từ đã được sử dụng?
Cách hỏi khác: Lỗi không cho sửa thông tin; Tại sao không sửa được mã hoặc tài khoản?
Hệ thống khóa các trường Mã, Loại, Tài khoản bên nợ, Tài khoản bên có, Nhật ký và Công ty khi loại chứng từ đã được sử dụng trong các bản ghi bù trừ công nợ. Khi người dùng cố gắng thay đổi các trường này, hệ thống ngăn chặn và báo lỗi. Xem mục Lưu thay đổi.

#### Loại bù trừ công nợ: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo mới là gì?
Hệ thống mặc định các giá trị sau: Thứ tự là 10, Kích hoạt là True, Loại là Bù trừ công nợ cùng đối tượng và Ghi sổ tự động là False. Trường Công ty được hệ thống tự động tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Loại bù trừ công nợ: Làm thế nào để tạo mới một loại bù trừ công nợ?
Cách hỏi khác: Các bước tạo loại bù trừ; Hướng dẫn tạo mới.
Người dùng truy cập menu Business Offset Types, chọn tạo mới và nhập các thông tin bắt buộc gồm Tên, Loại, Tài khoản bên nợ, Tài khoản bên có, Nhật ký và Công ty. Sau đó nhấn nút lưu để hoàn tất. Xem mục Tạo mới Loại bù trừ công nợ.

#### Loại bù trừ công nợ: Hệ thống báo lỗi gì khi cố gắng lưu thay đổi trên các trường bị khóa?
Cách hỏi khác: Thông báo lỗi khi lưu; Lỗi Cannot modify.
Hệ thống báo lỗi "Cannot modify [tên trường] on type(s) already used by business offset records: [tên loại chứng từ]". Lỗi này xảy ra khi các trường thuộc cấu hình khóa bị thay đổi trong khi loại chứng từ đã có bản ghi bù trừ công nợ. Xem mục Lưu thay đổi.

#### Loại bù trừ công nợ: Ai có quyền quản trị và xem dữ liệu loại bù trừ kinh doanh?
Cách hỏi khác: Phân quyền loại bù trừ; Ai được xem dữ liệu
Người dùng thuộc nhóm Người dùng loại bù trừ kinh doanh có quyền xem dữ liệu. Người dùng thuộc nhóm Quản trị viên loại bù trừ kinh doanh có quyền đọc, ghi, tạo và xóa. Xem mục Phân quyền.

#### Loại bù trừ công nợ: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Giá trị mặc định khi tạo mới; Tự động điền trường nào
Hệ thống tự động điền các giá trị sau: Thứ tự mặc định là 10, Kích hoạt mặc định là True, Loại mặc định là Bù trừ công nợ cùng đối tượng, Công ty mặc định tính lúc tạo mới và Ghi sổ tự động mặc định là False. Xem mục Giá trị tự động điền.

#### Loại bù trừ công nợ: Hệ thống có cho phép xóa loại bù trừ đã có liên kết không?
Cách hỏi khác: Xóa loại bù trừ đã dùng; Xóa loại bù trừ có liên kết
Hệ thống ngăn chặn việc xóa các loại chứng từ đã được sử dụng bởi các bản ghi bù trừ công nợ. Nếu loại bù trừ có liên kết, hệ thống dừng thao tác và báo lỗi. Xem mục Xóa.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn menu: Invoicing ‣ Configuration ‣ Accounting ‣ Business Offset Types hoặc Jobs ‣ Configuration ‣ Business Offset Types.

Các danh mục cần khai báo trước bao gồm:
*   Tài khoản bên nợ
*   Tài khoản bên có
*   Nhật ký
*   Công ty

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới loại bù trừ công nợ.
- Lưu và xác nhận thông tin loại bù trừ công nợ.
- Thực hiện các nghiệp vụ liên quan đến loại bù trừ công nợ.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới Loại bù trừ công nợ

1. Truy cập menu Business Offset Types.
2. Chọn tạo mới loại bù trừ công nợ.
3. Nhập các thông tin bắt buộc:
    - Tên
    - Loại
    - Tài khoản bên nợ
    - Tài khoản bên có
    - Nhật ký
    - Công ty
4. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống tạo mới loại bù trừ công nợ với các thông tin đã nhập.

## Kịch bản minh họa

Người dùng tạo mới một loại bù trừ công nợ để phục vụ việc xử lý công nợ giữa các đối tác hoặc các loại chứng từ khác nhau.

Các bước thực hiện:
1. Người dùng chọn tạo mới loại bù trừ công nợ.
2. Người dùng nhập các thông tin cấu hình cho loại bù trừ công nợ.
3. Người dùng nhấn Lưu để hệ thống kiểm tra và lưu trữ thông tin.

Kết quả:
Hệ thống lưu trữ loại bù trừ công nợ mới. Chứng từ không có trường trạng thái.

Số liệu minh họa:
- Tên loại bù trừ công nợ: Loại bù trừ nội bộ (số liệu minh họa).
- Các trường cấu hình khác: chưa xác định [?].

Bút toán:
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của bản ghi. | Tùy chỉnh Xboss |
| Thứ tự | Sequence | Thứ tự hiển thị của bản ghi. | Tùy chỉnh Xboss |
| Kích hoạt | Active | Trạng thái kích hoạt của bản ghi. | Tùy chỉnh Xboss |
| Mã | Code | Mã định danh cho bản ghi. | Tùy chỉnh Xboss |
| Loại | Type | Loại nghiệp vụ của bản ghi. | Tùy chỉnh Xboss |
| Tài khoản bên nợ | Debit Account | Tài khoản kế toán bên nợ. | Tùy chỉnh Xboss |
| Tài khoản bên có | Credit Account | Tài khoản kế toán bên có. | Tùy chỉnh Xboss |
| Nhật ký | Journal | Sổ nhật ký kế toán cho bản ghi. | Tùy chỉnh Xboss |
| Công ty | Company | Công ty quản lý bản ghi. | Tùy chỉnh Xboss |
| Bù trừ công nợ | Business Offsets | Danh sách các khoản bù trừ công nợ. | Tùy chỉnh Xboss |
| Khóa | Is Locked | Trạng thái khóa của bản ghi. | Tùy chỉnh Xboss |
| Ghi sổ tự động | Auto Post | Cài đặt ghi sổ tự động cho bản ghi. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Thứ tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Kích hoạt | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Mã | Người dùng nhập | - | - | Khóa khi Khóa |
| Loại | Người dùng nhập | mặc định Bù trừ công nợ cùng đối tượng | Luôn bắt buộc | Khóa khi Khóa |
| Tài khoản bên nợ | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Khóa |
| Tài khoản bên có | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Khóa |
| Nhật ký | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Khóa |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Khóa |
| Bù trừ công nợ | Người dùng nhập | - | - | Luôn sửa được |
| Khóa | Tự tính | tự tính từ Bù trừ công nợ | - | Luôn sửa được |
| Ghi sổ tự động | Người dùng nhập | mặc định False | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bù trừ công nợ cùng đối tượng | Bù trừ công nợ giữa các hóa đơn/chứng từ đối với cùng một đối tượng kinh doanh. |
| Bù trừ giữa hai đối tượng khác nhau | - |
| Bù trừ giữa NCC và khách hàng | Bường trừ công nợ giữa các hóa đơn/chứng từ đối với một nhà cung cấp và một khách hàng. |
| Bù trừ giữa hai khách hàng | Bường trừ công nợ giữa các hóa đơn/chất chứng từ đối với hai khách hàng. |
| Bù trừ tạm ứng / thu hộ | Bù trừ công n cả công nợ giữa các hóa đơn/chứng từ đối với các khoản mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục nợ đối với các khoản mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục mục loại nợ nợ nợ n các khoản mục mục mục chiếm nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ nợ n300000000000000000000000000 |

## Giá trị tự động điền

Lúc tạo mới:
- Thứ tự: mặc định 10
- Kích hoạt: mặc định True
- Loại: mặc định Bù trừ công nợ cùng đối tượng
- Công ty: mặc định tính lúc tạo mới [Code]
- Ghi sổ tự động: mặc định False

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: các trường thuộc cấu hình khóa không được thay đổi khi loại chứng từ đã được sử dụng bởi các bản ghi bù trừ công nợ. Thiếu thì hệ thống báo "Cannot modify [tên trường] on type(s) already used by business offset records: [tên loại chứng từ]"
- Các bước xử lý:
  1. Hệ thống kiểm tra các trường trong dữ liệu thay đổi có nằm trong danh sách cấu hình khóa hay không.
  2. Hệ thống kiểm tra xem loại chứng từ hiện tại đã có bản ghi bù trừ công nợ nào chưa.
  3. Nếu loại chứng từ đã được sử dụng và người dùng cố gắng thay đổi các trường bị khóa, hệ thống ngăn chặn và báo lỗi.
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: không có
- Điều kiện trước: loại bù trừ công nợ không được có liên kết với các bản ghi bù trừ công nợ. Thiếu thì hệ thống báo "Cannot delete type(s) already used by business offset records: %(names)s"
- Các bước xử lý:
  1. Hệ thống kiểm tra các loại bù trừ công nợ có liên kết với bản ghi bù trừ công nợ nào không.
  2. Nếu có liên kết, hệ thống dừng thao tác và báo lỗi.
  3. Nếu không có liên kết, hệ thống thực hiện xóa.
- Dữ liệu tự lấy: không có
- Kết quả: loại bù trừ công nợ bị xóa; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã | Khóa | Không thể sửa |
| Loại | Khóa | Không thể sửa |
| Tài khoản bên nợ | Khóa | Không thể sửa |
| Tài khoản bên có | Khóa | Không thể sửa |
| Nhật ký | Khóa | Không thể sửa |
| Công ty | Khóa | Không thể sửa |

Chi tiết điều kiện:
- Thêm mới: Chưa xác định [?].
- Xóa chứng từ: Hệ thống ngăn chặn việc xóa các loại chứng từ đã được sử dụng bởi các bản ghi bù trừ công nợ.

> **Quan trọng:** Hệ thống không cho phép chỉnh sửa các trường cấu hình nếu loại chứng từ đó đã được sử dụng trong các bản ghi bù trừ công nợ.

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
| account business offset user | có | - | - | - |
| account business offset admin | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng loại bù trừ kinh doanh có quyền xem dữ liệu. Người dùng thuộc nhóm Quản trị viên loại bù trừ kinh doanh có quyền đọc, ghi, tạo và xóa.

Quy tắc lọc bản ghi áp dụng cho mọi người thuộc nhóm quản trị viên và người dùng, chỉ cho phép xem dữ liệu của công ty đang chọn hoặc không có công ty. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền mẫu dữ liệu và quy tắc lọc. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống hỗ trợ đa công ty với trường công ty trên mẫu dữ liệu và quy tắc lọc theo công ty. Các chức năng và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ thực thi các tác vụ vượt phân quyền khi cần thiết.

Vai trò Quản trị viên loại bù trừ kinh doanh có quyền quản trị đầy đủ trên loại bù trừ kinh doanh. Vai trò Người dùng loại bù trừ kinh doanh chỉ có quyền xem [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Bù trừ công nợ | Danh sách dòng con của chứng từ | Bù trừ công nợ |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-123 | Trường Business Offsets không xuất hiện trên giao diện người dùng nhưng vẫn cần thiết cho logic xử lý dữ liệu. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_type.md#trường) | Giữ nguyên vì trường này phục vụ cho việc tính toán và kiểm tra điều kiện khóa dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_business_offset_type.md](../../_tech/ke_toan_tai_chinh/account_business_offset_type.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
