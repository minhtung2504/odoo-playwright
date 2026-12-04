---
title: Mô hình phân bổ phân tích
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.analytic.distribution.model
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Mô hình phân bổ phân tích

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mô hình phân bổ phân tích dùng để thiết lập các quy tắc phân bổ dữ liệu phân tích.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng xem thông tin mô hình phân bổ phân tích.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút View mở cửa sổ hiển thị chi tiết mô hình phân bổ phân tích hiện tại.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi công ty nếu tài khoản phân tích thuộc công ty khác.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nút View trên Mô hình phân bổ phân tích làm gì?
Cách hỏi khác: Bấm nút View để làm gì?
Hệ thống mở cửa sổ hiển thị chi tiết của Mô hình phân bổ phân tích hiện tại.
Xem mục Nút bấm và chức năng.

#### Mô hình phân bổ phân tích: Hệ thống tự động điền trường nào khi tạo mới?
Cách hỏi khác: Trường nào được tự động điền khi tạo mới?
Hệ thống mặc định điền trường Công ty lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Mô hình phân bổ phân tích: Tại sao không thể xóa hoặc sửa mô hình phân bổ?
Cách hỏi khác: Điều kiện xóa và sửa là gì?
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Sửa và xóa theo trạng thái.

#### Mô hình phân bổ phân tích: Ai có quyền xóa mẫu phân bổ phân tích?
Cách hỏi khác: Nhóm nào được quyền xóa?
Nhóm kế toán và nhóm hóa đơn được quyền Đọc, Ghi, Tạo và Xóa mẫu phân bổ phân tích.
Xem mục Phân quyền.

#### Ai có quyền tạo và xóa mô hình phân bổ phân tích?
Cách hỏi khác: Ai được phép tạo và xóa mẫu phân bổ; Quyền tạo xóa mẫu phân bổ thuộc về ai?
Nhóm kế toán và nhóm hóa đơn được quyền Đọc, Ghi, Tạo và Xóa mẫu phân bổ phân tích. Xem mục Phân quyền.

#### Mô hình phân bổ phân tích: Hệ thống có quy tắc gì khi thiết lập phân bổ với tài khoản phân tích?
Cách hỏi khác: Lưu ý gì khi thiết lập phân bổ; Cảnh báo khi thiết lập phân bổ là gì?
Hệ thống hiển thị thông báo khi người dùng thiết lập phân bổ với tài khoản phân tích thuộc một công ty cụ thể nhưng mô hình lại được chia sẻ giữa các công ty hoặc thuộc công công ty khác. Xem mục Sửa và xóa theo trạng thái.

#### Mô hình phân bổ phân tích: Người dùng thuộc nhóm chỉ đọc có quyền gì?
Cách hỏi khác: Nhóm chỉ đọc được làm gì; Quyền của nhóm chỉ đọc là gì?
Nhóm chỉ đọc được quyền Đọc mẫu phân bổ phân tích. Xem mục Phân quyền.

#### Các danh mục nào cần khai báo trước khi dùng mô hình phân bổ phân tích?
Cách hỏi khác: Cần chuẩn bị gì trước khi dùng; Các danh mục cần khai báo trước là gì?
Các danh mục cần khai báo trước gồm Đối tác, Danh mục đối tác, Công ty, Sản phẩm, Danh mục sản phẩm, Tài khoản chi phí, Kế hoạch Phân tích theo Phòng ban, Tài khoản định giá kho (Nhập). Xem mục Cấu hình trước khi dùng.

#### Hệ thống có quy định về việc sửa hoặc xóa mô hình phân bổ phân tích không?
Cách hỏi khác: Có thể xóa mẫu phân bổ không; Khi nào được sửa mẫu phân tích?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Configuration ‣ Analytic Accounting ‣ Analytic Distribution Models.

Các danh mục cần khai báo trước:
- Đối tác
- Danh mục đối tác
- Công ty
- Sản phẩm
- Danh mục sản phẩm
- Tài khoản chi phí
- Kế hoạch Phân tích theo Phòng ban
- Tài khoản định giá kho (Nhập)

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Mô hình phân bổ phân tích không có trường trạng thái.

### Các bước chính của chức năng
1. Xem thông tin mô hình phân bổ phân tích.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Analytic Distribution Models.
2. Nhấn nút View.
3. Hệ thống hiển thị giao diện để tạo mới.

Kết quả: Hệ thống hiển thị các trường thông tin để thiết lập mô hình phân bổ phân tích.

## Kịch bản minh họa

Người dùng thực hiện xem thông tin chi tiết của một mô hình phân bổ phân tích hiện có.

1. Người dùng nhấn nút Xem trên bản ghi Mô hình phân bổ phân tích.
2. Hệ thống mở cửa sổ hiển thị chi tiết của Mô hình phân bổ phân tích hiện tại.
3. Người dùng xem các thông tin mô tả của mô hình.

Lưu ý:
> **Quan trọng:** Hệ thống không cho phép hoàn tác sau khi thực hiện xem thông tin.

Dữ liệu hệ thống tự điền:
- Các thông tin chi tiết của Mô hình phân bổ phân tích hiện tại chưa xác định [?].

Chứng từ được sinh:
- Không có chứng từ nào được sinh trong kịch bản này.

Bút toán:
- Không có bút toán nào được sinh trong kịch bản này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (12 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đối tác | Partner | Chọn đối tác để áp dụng phân bổ phân tích. | Chuẩn Odoo |
| Danh mục đối tác | Partner Category | Chọn danh mục đối tác để áp dụng phân bổ phân tích. | Chuẩn Odoo |
| Công ty | Company | Chọn công ty để áp dụng phân bổ phân tích. | Chuẩn Odoo |
| Tiền tố tài khoản | Accounts Prefix | Áp dụng phân bổ phân tích cho các tài khoản có tiền tố này. | Chuẩn Odoo |
| Sản phẩm | Product | Chọn sản phẩm để áp dụng phân bổ phân tích. | Chuẩn Odoo |
| Danh mục sản phẩm | Product Category | Nhóm sản phẩm sử dụng tài khoản phân tích được chỉ định. | Chuẩn Odoo |
| Phòng ban | Departments | - | Tùy chỉnh Xboss |
| Tài khoản chi phí | Expense Account | - | Tùy chỉnh Xboss |
| Phòng ban phân tích | Analytic Departments | - | Tùy chỉnh Xboss |
| Kế hoạch Phân tích theo Phòng ban | Analytic Plan Department | - | Tùy chỉnh Xboss |
| Vị trí kho | Stock Location | Các vị trí kho được sử dụng để khớp dòng này cho định giá xuất kho. | Tùy chỉnh Xboss |
| Tài khoản định giá kho (Nhập) | Stock Valuation Account (Incoming) | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đối tác | Người dùng nhập | - | - | Luôn sửa được |
| Danh mục đối tác | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tiền tố tài khoản | Người dùng nhập | - | - | Luôn sửa được |
| Sản phẩm | Người dùng nhập | - | - | Luôn sửa được |
| Danh mục sản phẩm | Người dùng nhập | - | - | Luôn sửa được |
| Phòng ban | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản chi phí | Người dùng nhập | - | - | Luôn sửa được |
| Phòng ban phân tích | Tự tính | tự tính từ Phòng ban (có lưu) | - | Luôn sửa được |
| Kế hoạch Phân tích theo Phòng ban | Tự tính | tự tính | - | Luôn sửa được |
| Vị trí kho | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản định giá kho (Nhập) | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Phòng ban phân tích

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| View | luôn hiện | - | Chuẩn Odoo | có |

#### View
- Kích hoạt: nút View trên Mô hình phân bổ phân tích
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị chi tiết của Mô hình phân bổ phân tích hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Mô hình phân bổ phân tích không có công thức.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Công ty | "You defined a distribution with analytic account(s) belonging to a specific company but a model shared between companies or with a different company" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
- Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

> **Lưu ý:** Hệ thống hiển thị thông báo khi người dùng thiết lập phân bổ với tài khoản phân tích thuộc một công ty cụ thể nhưng mô hình lại được chia sẻ giữa các công ty hoặc thuộc công ty khác.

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
| analytic accounting | có | có | có | có |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn hoặc các công ty con của công ty đó. Quy tắc này áp dụng cho mọi người.

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các nhóm.

Mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống thực hiện một số chức năng vượt phân quyền để đảm bảo tính toán dữ liệu chính xác.

Nhóm kế toán được quyền Đọc, Ghi, Tạo và Xóa mẫu phân bổ phân tích.
Nhóm hóa đơn được quyền Đọc, Ghi, Tạo và Xóa mẫu phân bổ phân tích.
Nhóm chỉ đọc được quyền Đọc mẫu phân bổ phân tích.
Vai trò của người dùng phụ thuộc vào các nhóm được gán cho họ. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-042 | Hệ thống tự động tìm kiếm mô hình phân bổ chi phí dựa trên các trường dữ liệu được cung cấp. Khi gặp lỗi trong quá trình tính toán điểm số khớp nối, hệ thống bỏ qua và tiếp tục xử lý các bản ghi khác. | Việc bỏ qua lỗi giúp hệ thống không bị dừng đột ngột khi dữ liệu đầu vào không khớp với quy tắc phân bổ, nhưng có thể khiến người dùng không nhận diện được lỗi dữ liệu. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_distribution_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế xử lý ngoại lệ để đảm bảo tính liên tục của quy trình nghiệp vụ. |
| HT-KT-043 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình từ tham số hệ thống nhằm xác định xem có thực hiện tính toán phân bổ phân tích theo phòng ban hay không. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_distribution_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KT-044 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình từ tham số cấu hình hệ thống cho trường Thành phần kế hoạch phân tích. | Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo quyền truy cập vào tham số cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_distribution_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn cho việc truy cập tham số cấu hình hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_analytic_distribution_model.md](../../_tech/ke_toan_tai_chinh/account_analytic_distribution_model.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
