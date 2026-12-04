---
title: Dòng loại thanh toán
linh_vuc: Kế toán – Mở rộng
loai: chung_tu
model: account.payment.type.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Dòng loại thanh toán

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

#### Dòng loại thanh toán: Nếu xóa một dòng loại thanh toán đang được sử dụng thì hệ thống xử lý thế nào?
Cách hỏi khác: Xóa dòng loại thanh toán đang có liên kết; Xóa dòng loại thanh toán đang dùng
Hệ thống sẽ xóa liên kết với sổ nhật ký thay vì xóa dữ liệu khỏi cơ sở dữ liệu. Xem mục Xóa chứng từ.

#### Dòng loại thanh toán: Làm thế nào để thêm hoặc xóa dòng loại thanh toán?
Cách hỏi khác: Cách thêm dòng loại thanh toán; Cách xóa dòng loại thanh toán
Dòng loại thanh toán có thể được thêm hoặc xóa khi chưa có chứng từ thanh toán nào sử dụng dòng đó. Xem mục Thêm và xóa.

#### Dòng loại thanh toán: Tại sao hệ thống báo lỗi khi lưu thay đổi tên?
Cách hỏi khác: Lỗi trùng tên dòng loại thanh toán; Tại sao không lưu được tên
Hệ thống báo lỗi nếu có hai dòng loại thanh toán cùng loại và cùng tên trên một sổ nhật ký. Xem mục Quy tắc chặn.

#### Dòng loại thanh toán: Khi tạo mới dòng loại thanh toán, trường Trình tự mặc định là bao nhiêu?
Cách hỏi khác: Giá trị mặc định của Trình tự; Trình tự mặc định khi tạo mới
Trình tự mặc định là 10. Xem mục Giá trị tự động điền.

#### Dòng loại thanh toán: Làm thế nào để tạo mới dòng loại thanh toán?
Cách hỏi khác: Cách tạo dòng loại thanh toán; Các bước tạo mới
Người dùng cần truy cập vào menu tương ứng, nhấn nút tạo mới, nhập thông tin vào các trường bắt buộc và nhấn nút lưu. Xem mục Hướng dẫn thao tác.

#### Dòng loại thanh toán: Ai có quyền quản lý loại khoản thanh toán?
Cách hỏi khác: Quyền hạn đối với loại khoản thanh toán; Phân quyền loại khoản thanh toán
Nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa đối với loại khoản thanh toán. [?]
Xem mục Phân quyền.

#### Dòng loại thanh toán: Trường Trình tự tự động điền giá trị nào?
Cách hỏi khác: Giá trị mặc định của Trình tự; Trình tự tự động điền gì
Trình tự mặc định là 10 khi tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Loại thanh toán
- TK thanh toán
- Nhật ký
- Công ty
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Tạo mới dòng loại thanh toán.
- Lưu và xác nhận thông tin dòng loại thanh toán.

## Hướng dẫn thao tác

1. Truy cập vào menu tương ứng.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào các trường bắt buộc.
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới dòng loại thanh toán.

Lưu ý: Các trường bắt buộc chưa được xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới dòng loại thanh toán

1. Tạo mới dòng loại thanh toán.
2. Lưu và xác nhận thông tin dòng loại thanh toán.

Hệ thống tự điền các trường sau:
- Chưa xác định [?]

Chứng từ được sinh:
- Chưa xác định [?]

Bút toán Nợ/Có:
- Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Dùng để đặt tên cho bản ghi. | Tùy chỉnh Xboss |
| Trình tự | Sequence | Dùng để sắp xếp thứ tự hiển thị. | Tùy chỉnh Xboss |
| Loại thanh toán | Payment Type | Dùng để chọn loại thanh toán. | Tùy chỉnh Xboss |
| TK thanh toán | Payment Account Id | Dùng để chọn tài khoản thanh toán. | Tùy chỉnh Xboss |
| Nhật ký | Journal Id | Nhật ký dùng để ghi nhận thanh toán. | Tùy chỉnh Xboss |
| Mã | Code | Dùng để quản lý mã định danh. | Tùy chỉnh Xboss |
| Loại thanh toán | Payment Type | Dùng để phân loại thanh toán. | Tùy chỉnh Xboss |
| Công ty | Company Id | Dùng để chọn công ty quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Loại thanh toán | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| TK thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Nhật ký | Người dùng nhập | - | - | Luôn sửa được |
| Mã | Tự lấy | lấy từ Loại thanh toán | - | Luôn sửa được |
| Loại thanh toán | Tự lấy | lấy từ Loại thanh toán | - | Luôn sửa được |
| Công ty | Tự lấy | lấy từ Nhật ký | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Tên | "You can't have two payment type lines of the same payment type (%s) and with the same name (%s) on a single journal." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| - | - | - |
| Dòng loại thanh toán | Chưa xác định [?] | Chưa xác định [?] |

Thêm và xóa
Dòng loại thanh toán có thể được thêm hoặc xóa khi chưa có chứng từ thanh toán nào sử dụng dòng đó.

Xóa chứng từ
Hệ thống chỉ cho phép xóa dòng loại thanh toán khi số lượng chứng từ thanh toán liên kết với dòng đó bằng 0. Nếu dòng loại thanh toán đang được sử dụng, hệ thống sẽ xóa liên kết với sổ nhật ký thay vì xóa dữ liệu khỏi cơ sở dữ liệu.

> **Lưu ý:** Hệ thống thực hiện việc ngắt liên kết với sổ nhật ký đối với các dòng loại thanh toán không còn được sử dụng.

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

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quyền thực hiện hành động. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các quy tắc. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống cho phép thực hiện hành động vượt phân quyền trong trường hợp xóa bản ghi. Nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa đối với loại khoản thanh toán. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-127 | Hệ thống ngăn chặn việc xóa dòng loại thanh toán nếu dòng đó đang được sử dụng trong các chứng từ thanh toán. Khi người dùng thực hiện hành động xóa, hệ thống tự động gỡ bỏ liên kết với sổ nhật ký thay vì xóa bỏ hoàn toàn dữ liệu. | Đảm bảo tính toàn vẹn của liệu dữ liệu lịch sử thanh toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là bảo vệ dữ liệu. |
| HT-KT-128 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến dữ liệu kế toán hay quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md#trường) | Giữ nguyên vì trường này phục vụ mục đích hiển thị và có ràng buộc dữ liệu. |
| HT-KT-129 | Trường Số thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md#trường) | Giữ nguyên. |
| HT-KT-130 | Trường Loại thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc báo cáo chưa được quét. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_payment_type_line.md](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
