---
title: Tài khoản khớp trong vị thế tài chính
linh_vuc: Kế toán – Mở rộng
loai: chung_tu
model: account.fiscal.position.account
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Tài khoản khớp trong vị thế tài chính

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Tài khoản khớp trong vị thế tài chính là bản ghi chứa thông tin chi tiết của tài khoản khớp.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới tài khoản khớp trong vị thế tài chính bằng cách nhập thông tin và lưu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi tài khoản nguồn hoặc khi tài khoản vị thế tài chính bị trùng lặp.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tài khoản khớp trong vị thế tài chính: Bấm nút Lưu khi tạo mới có tác dụng gì?
Cách hỏi khác: -
Lưu tài khoản khớp trong vị thế tài chính
Hệ thống tạo mới bản ghi Tài khoản khớp trong vị thế tài chính. Điều kiện sau khi người dùng nhập các thông tin bắt buộc.
Xem mục Tạo mới.

#### Làm thế nào để tạo mới tài khoản khớp trong vị thế tài chính?
Cách hỏi khác: -
Cách tạo mới tài khoản khớp trong vị thế tài chính;Các bước tạo mới
Nhấn nút Tạo mới, nhập các thông tin bắt buộc và nhấn nút Lưu. Hệ thống sẽ tạo mới bản ghi Tài khoản khớp trong vị thế tài chính.
Xem mục Tạo mới.

#### Làm thế nào để sửa hoặc xóa tài khoản khớp trong vị thế tài chính?
Cách hỏi khác: -
Cách sửa tài khoản;Cách xóa tài khoản
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Sửa và xóa theo trạng thái.

#### Tài khoản khớp trong vị thế tài chính: Hệ thống có tự động điền thông tin nào cho tài khoản khớp không?
Cách hỏi khác: -
Có tự động điền không; các trường tự động điền
Chưa đủ dữ liệu trong tài liệu.
Xem mục Giá trị tự động điền.

#### Làm thế nào để tạo mới tài khoản khớp trong vị thế tài chính?
Cách hỏi khác: -
Các bước tạo mới; cách tạo tài khoản khớp
Nhấn nút Tạo mới tại menu Tài khoản khớp trong vị thế tài chính, nhập các thông tin bắt buộc và nhấn nút Lưu.
Xem mục Tạo mới.

## Cấu hình trước khi dùng

Đường dẫn menu: không có
Danh mục cần khai báo trước: Tài khoản nguồn
Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới tài khoản khớp trong vị thế tài chính.
2. Nhập các thông tin chi tiết của tài khoản khớp.
3. Lưu và xác nhận thông tin.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập vào menu Tài khoản khớp trong vị thế tài chính.
2. Nhấn nút Tạo mới.
3. Nhập các thông tin bắt buộc.
4. Nhấn nút Lưu.

Kết quả: Hệ thống tạo mới bản ghi Tài khoản khớp trong vị thế tài chính.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới tài khoản khớp trong vị thế tài chính

1. Người dùng tạo mới tài khoản khớp trong vị thế tài chính.
2. Người dùng nhập các thông tin chi tiết của tài khoản khớp.
3. Người dùng lưu và xác nhận thông tin.

Hệ thống tự điền: chưa xác định [?].
Chứng từ được sinh: chưa xác định [?].
Bút toán Nợ/Có: chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 3 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tài khoản nguồn | Source Account | Chọn tài khoản nguồn cho giao dịch. | Chuẩn bị ghi đè |
| Loại tài khoản nguồn | Src Account Type | Xác định loại tài khoản nguồn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tài khoản nguồn | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Loại tài khoản nguồn | Tự tính | tự tính từ Tài khoản nguồn | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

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
| Lưu thay đổi Tài khoản nguồn, Tài khoản để dùng thay thế | "Account Mapping: Account to Use Instead must be same type with source account (apply only for type Receivable/Payable)" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "An account fiscal position could be defined only one time on same accounts." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Tài khoản khớp trong vị thế tài chính | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Chi tiết điều kiện:
- Việc thêm hoặc xóa dữ liệu tại các trường chưa xác định [?].
- Việc xóa chứng từ tại các trạng thái chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý tài khoản có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu tài khoản vị trí tài chính. Người dùng cơ bản chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người dựa trên cấu hình đa công ty. Hệ thống có trường công ty và quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các quyền truy cập được gộp theo nhóm: người dùng cần thỏa mãn ít nhất một quy tắc của nhóm để được cấp quyền.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để vượt phân quyền trong các trường hợp đặc biệt.

Vai trò Quản lý tài khoản có quyền quản trị tài khoản vị trí tài chính. Vai trò người dùng cơ bản có quyền xem tài khoản vị trí tài chính. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-051 | Trường Loại tài khoản nguồn không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_fiscal_position_account.md#trường) | Giữ nguyên vì trường này được tính toán tự động và chỉ dùng để kiểm tra tính hợp lệ của dữ liệu. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_fiscal_position_account.md](../../_tech/ke_toan_tai_chinh/account_fiscal_position_account.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
