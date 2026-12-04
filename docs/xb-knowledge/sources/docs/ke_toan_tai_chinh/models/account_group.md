---
title: Nhóm tài khoản
linh_vuc: Kế toán – Mở rộng
loai: chung_tu
model: account.group
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Nhóm tài khoản

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Nhóm tài khoản không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới nhóm tài khoản, cập nhật thông tin nhóm tài khoản, xóa nhóm tài khoản.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Bắt đầu tiền tố mã, Kết thúc tiền tố mã hoặc Chính.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nhóm tài khoản: Khi xóa một nhóm tài khoản, hệ thống xử lý các tài khoản con như thế nào?
Cách hỏi khác: Xóa nhóm tài khoản thì tài khoản thuộc nhóm đó đi đâu; Xóa nhóm tài khoản ảnh hưởng gì
Hệ thống cập nhật nhóm của các tài khoản thuộc nhóm bị xóa về nhóm cha. Đồng thời, hệ thống cập nhật nhóm cha của các nhóm con thuộc nhóm bị xóa về nhóm cha của nhóm bị xóa.
Xem mục Sửa và xóa theo trạng thái.

#### Nhóm tài khoản: Tại sao không thể sửa trường Công ty của nhóm tài khoản?
Cách hỏi khác: Không sửa được công ty; Lỗi sửa trường công ty
Trường Công ty được thiết lập ở chế độ Không sửa tay. Hệ thống không cho phép chỉnh sửa trường này.
Xem mục Sửa và xóa theo trạng thái.

#### Nhóm tài khoản: Hệ thống báo lỗi gì khi độ dài tiền tố mã bắt đầu và kết thúc không khớp nhau?
Cách hỏi khác: Lỗi độ dài tiền tố mã; Lỗi starting and ending code prefix
Hệ thống báo lỗi "The length of the starting and the ending code prefix must be the same" khi lưu thay đổi.
Xem mục Quy tắc chặn.

#### Nhóm tài khoản: Khi tạo mới nhóm tài khoản, trường Công ty được điền như thế nào?
Cách hỏi khác: Công ty tự động điền không; Công ty mặc định khi tạo
Trường Công ty được hệ thống tự động điền mặc định lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Nhóm tài khoản: Hệ thống có cho phép sửa trường Công ty sau khi tạo không?
Cách hỏi khác: Có sửa được công ty không?; Trường công ty có cho sửa không?
Hệ thống không cho phép chỉnh sửa thủ công trường Công ty.
Xem mục Sửa và xóa theo trạng thái.

#### Nhóm tài khoản: Hệ thống xử lý thế nào khi xóa một nhóm tài khoản?
Cách hỏi khác: Xóa nhóm tài khoản thì sao?; Xóa nhóm tài khoản có ảnh hưởng gì không?
Hệ thống cập nhật nhóm của các tài khoản thuộc nhóm bị xóa về nhóm cha.
Hệ thống cập nhật nhóm cha của các nhóm con thuộc nhóm bị xóa về nhóm cha của nhóm bị xóa.
Xem mục Xóa chứng từ.

#### Nhóm tài khoản: Ai có quyền xóa nhóm tài khoản?
Cách hỏi khác: Ai được xóa nhóm tài khoản?; Quyền xóa nhóm tài khoản thuộc về ai?
Vai trò Quản trị viên kế toán có quyền Đọc, Ghi, Tạo và Xóa bản ghi.
Xem mục Phân quyền.

#### Nhóm tài khoản: Hệ thống báo lỗi gì khi tạo nhóm tài khoản bị lặp vòng?
Cách hỏi khác: Lỗi gì khi tạo nhóm lặp?; Tạo nhóm tài khoản bị lặp báo lỗi gì?
Hệ thống thông báo lỗi "You cannot create recursive groups."
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Đường dẫn menu: Kế toán ‣ Cấu hình ‣ Thiết lập
Danh mục cần khai báo trước: không có
Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Nhóm tài khoản không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới nhóm tài khoản.
2. Cập nhật thông tin nhóm tài khoản.
3. Xóa nhóm tài khoản.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Chọn chức năng tạo mới trong nhóm tài khoản.
2. Nhập thông tin vào các trường bắt buộc:
   - Tên
   - Công ty
3. Nhấn nút lưu để tạo mới chứng từ.

Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

1. Người dùng chọn tạo mới nhóm tài khoản.
2. Người dùng nhập các thông tin cần thiết cho nhóm tài khoản.
3. Hệ thống lưu thông tin nhóm tài khoản.

Số liệu minh họa:
- Tên nhóm tài khoản: Nhóm tài khoản vay ngắn hạn.
- Mô tả: Nhóm tài khoản dùng cho các khoản vay ngắn hạn.

Trạng thái và chứng từ:
- Hệ thống không có trường trạng thái cho nhóm tài khoản.
- Hệ thống không sinh chứng từ khi tạo mới nhóm tài khoản.
- Hệ thống không phát sinh bút toán Nợ/Có khi tạo mới nhóm tài khoản.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 2 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của chứng từ hoặc đối tượng. | Chuẩn Odoo |
| Bắt đầu tiền tố mã | Code Prefix Start | Đoạn mã bắt đầu cho mã định danh. | Chuẩn Odoo |
| Kết thúc tiền tố mã | Code Prefix End | Đoạn mã kết thúc cho mã định danh. | Chuẩn Odoo |
| Công ty | Company Id | Công ty quản lý đối tượng. | Chuẩn Odoo |
| Loại | Type | Phân loại đối tượng theo loại nghiệp vụ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Bắt đầu tiền tố mã | Tự tính | tự tính từ Kết thúc tiền tố mã (có lưu) | - | Luôn sửa được |
| Kết thúc tiền tố mã | Tự tính | tự tính từ Bắt đầu tiền tố mã (có lưu) | - | Luôn sửa được |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Loại | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Bắt đầu tiền tố mã, Kết thúc tiền tố mã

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
| Lưu thay đổi Bắt đầu tiền tố mã, Kết thúc tiền tố mã | "Account Groups with the same granularity can't overlap" | [?] |
| Lưu thay đổi Chính | "You cannot create recursive groups." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The length of the starting and the ending code prefix must be the same" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | Không sửa tay | Không |

Thêm và xóa
Hệ thống kiểm tra vòng lặp khi tạo nhóm mới. Thông báo lỗi: "You cannot create recursive groups."

Xóa chứng từ
Hệ thống thực hiện các hành động sau khi xóa:
- Cập nhật nhóm của các tài khoản thuộc nhóm bị xóa về nhóm cha.
- Cập nhật nhóm cha của các nhóm con thuộc nhóm bị xóa về nhóm cha của nhóm bị xóa.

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
| Show Accounting Features - Readonly | có | - | - | - |

Mức tin cậy: [UI]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập được gộp từ các nhóm mà người dùng thuộc về; nếu người dùng thuộc nhiều nhóm, chỉ cần một nhóm cho phép quyền là đủ. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Hệ thống hỗ trợ đa công ty với trường Công ty trên các bản ghi và quy tắc lọc theo công ty đang chọn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo vận hành hệ thống.

Vai trò Quản trị viên kế toán có quyền Đọc, Ghi, Tạo và Xóa bản ghi. Vai trò Chỉ đọc kế toán có quyền Đọc bản ghi. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-079 | Trường Loại tài khoản không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_group.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho nội bộ hoặc cho các chức năng khác không cần hiển thị. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_group.md](../../_tech/ke_toan_tai_chinh/account_group.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
