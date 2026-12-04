---
title: wizard.l10n_vn.c200_s12dn
linh_vuc: Kế toán & Tài chính
loai: wizard
model: wizard.l10n_vn.c200_s12dn
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# wizard.l10n_vn.c200_s12dn

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Stock Card (S12-DN) dùng để theo dõi lịch sử luân chuyển hàng hóa.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): Ngày mở kho bằng Ngày của chuyển động kho gần nhất có sản phẩm trùng khớp và điểm đến nằm trong các vị trí con của vị trí hiện tại
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### wizard.l10n_vn.c200_s12dn: stock.card.s12dn: Nếu không có bất kỳ chuyển động nào của sản phẩm thì ngày mở kho là ngày nào?
Cách hỏi khác: Không có chuyển động thì lấy ngày nào?; Trường hợp không có chuyển động?
Hệ thống lấy ngày hiện tại. Ví dụ: Nếu không có bất kỳ chuyển động nào của sản phẩm A, hệ thống xác định Ngày mở kho là ngày hiện tại (số liệu minh họa: 15/05/2024).
Xem mục Công thức tính.

#### wizard.l10n_vn.c200_s12dn: stock.card.s12dn: Có thể tự chỉnh sửa mô tả sản phẩm hoặc đơn vị tính trên chứng từ không?
Cách hỏi khác: Có sửa được Product Description không?; Có sửa được Uom Id không?
Không. Các trường Product Description, Uom Id và Internal Reference không cho phép sửa tay ở tất cả các trạng thái vì hệ thống tự tính hoặc tự lấy.
Xem mục Sửa và xóa theo trạng thái.

#### wizard.l10n_vn.c200_s12dn: stock.card.s12dn: Nhấn nút lưu khi tạo mới chứng từ sẽ có kết quả gì?
Cách hỏi khác: Lưu chứng từ xong hệ thống làm gì?; Sau khi nhấn lưu?
Hệ thống tạo mới chứng từ với thông tin Sản phẩm đã nhập.
Xem mục Hướng dẫn thao tác.

#### wizard.l10n_vn.c200_s12dn: stock.card.s12dn: Có thể xóa chứng từ này không?
Cách hỏi khác: Có xóa được không?; Cho phép xóa không?
Chưa xác định [?].
Xem mục Các trường.

#### wizard.l10n_vn.c200_s12dn: stock.card.s12dn: Tại sao không thấy dữ liệu của công ty khác?
Cách hỏi khác: Tại sao không thấy dữ liệu công ty khác?; Tại sao không hiện dữ liệu?
Mẫu dữ liệu này không có trường công ty và chưa có quy tắc lọc công ty.
Xem mục Phân quyền.

#### wizard.l10n_vn.c200_s12dn: stock.card.edit: Các trường Sản phẩm, Đơn vị tính và Mã nội bộ có cho sửa không?
Cách hỏi khác: Có sửa được mô tả sản phẩm không; Đơn vị tính có cho chỉnh sửa không?
Các trường Product Description, Uom Id và Internal Reference không cho sửa tay ở tất cả các trạng thái. Các trường này được hệ thống tự tính hoặc tự lấy.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào hệ thống qua các đường dẫn sau để xem báo cáo:
*   Kho ‣ Báo cáo pháp lý Việt Nam ‣ Thẻ kho (S12-DN)
*   Hóa đơn ‣ Báo cáo ‣ Báo cáo kho ‣ Thẻ kho (S12-DN)

Các danh mục cần khai báo trước:
*   Sản phẩm
*   Đơn vị tính

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

1. Truy cập menu Stock Card (S12-DN).
2. Chọn tạo mới chứng từ.
3. Nhập thông tin vào trường Sản phẩm.
4. Nhấn nút lưu để tạo chứng từ.

Kết quả: Hệ thống tạo mới chứng từ với thông tin Sản phẩm đã nhập.

## Kịch bản minh họa

Người dùng thực hiện các bước để xác định ngày mở kho cho sản phẩm A.

1. Hệ thống kiểm tra lịch sử luân chuyển hàng hóa của sản phẩm A.
2. Hệ thống tìm kiếm chuyển động kho gần nhất có sản phẩm trùng khớp và điểm đến nằm trong các vị trí con của vị trí hiện tại.
3. Hệ thống tự động điền vào trường Ngày mở kho dựa trên trường Ngày của chuyển động kho.
4. Nếu không tìm thấy chuyển động nào phù hợp, hệ thống lấy ngày hiện tại làm Ngày mở kho [Code].

Ví dụ minh họa:
- Sản phẩm A có chuyển động nhập kho vào ngày 01/01/2024 tại vị trí con của vị trí hiện tại.
- Hệ thống xác định Ngày mở kho là 01/01/2024.
- Trường hợp không có bất kỳ chuyển động nào của sản phẩm A, hệ thống xác định Ngày mở kho là ngày hiện tại (ví dụ: 15/05/2024).

> **Lưu ý:** Chứng từ này không có trường trạng thái.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Product | Product | Chọn sản phẩm. | Tùy chỉnh Xboss |
| Product Description | Product Description | Mô tả chi tiết sản phẩm. | Tùy chỉnh Xboss |
| Uom Id | Uom Id | Chọn đơn vị tính. | Tùy chỉnh Xboss |
| Internal Reference | Internal Reference | Mã nội bộ. | Tùy chỉnh Xboss |
| Opening Date | Opening Date | Ngày bắt đầu sử dụng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Product | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Product Description | Tự lấy | lấy từ Product | - | Không sửa tay (tự tính hoặc tự lấy) |
| Uom Id | Tự lấy | lấy từ Product | - | Không sửa tay (tự tính hoặc tự lấy) |
| Internal Reference | Tự lấy | lấy từ Product | - | Không sửa tay (tự tính hoặc tự lấy) |
| Opening Date | Tự tính | tự tính từ Product, Location id | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Ngày mở kho
Hệ thống tự động xác định ngày mở kho dựa trên lịch sử luân chuyển hàng hóa.
Công thức: Ngày mở kho = Ngày của chuyển động kho gần nhất có sản phẩm trùng khớp và điểm đến nằm trong các vị trí con của vị trí hiện tại.
Nếu không tìm thấy chuyển động nào phù hợp, hệ thống lấy ngày hiện tại.
Ngày được lấy từ trường Ngày của chuyển động kho.
Trường hợp biên: Nếu không có chuyển động nào thỏa mãn điều kiện, hệ thống lấy ngày hiện tại [Code].
Số liệu minh họa:
- Sản phẩm A có chuyển động nhập kho vào ngày 01/01/2024 tại vị trí con của vị trí hiện tại.
- Hệ thống xác định Ngày mở kho là 01/01/2024.
- Nếu không có bất kỳ chuyển động nào của sản phẩm A, hệ thống xác định Ngày mở kho là ngày hiện tại (ví dụ: 15/05/2024).

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Product Description | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Uom Id | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Internal Reference | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |

Chứng từ không có quy định về việc thêm hoặc xóa tại các trạng thái cụ thể.
Chứng từ không có quy định về trạng thái cho phép xóa.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Stock Card

Đường dẫn truy cập
Truy cập từ menu báo cáo trong module quản lý kho.

Quyền xem
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Chưa xác định [?].

Định dạng và khổ giấy
Báo cáo sử dụng định dạng PDF với khổ giấy Portrait.

Cách thức in
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc công ty tương ứng. Hiện tại, mẫu dữ liệu này không có trường công ty và chưa có quy tắc lọc công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Nhóm quản trị kho kế thừa quyền của nhóm người dùng kho.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò quản trị kho có quyền xem, tạo và chỉnh sửa bản ghi trong mẫu dữ liệu này. Các vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-047 | Trường Mô tả sản phẩm không xuất hiện trên giao diện người dùng. | Người dùng không thấy thông tin mô tả sản phẩm trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s12dn.md#trường) | Giữ nguyên vì trường này được sử dụng để in báo cáo. |
| HT-KT-048 | Trường Đơn vị tính không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s12dn.md#trường) | Giữ nguyên vì trường này được sử dụng để lấy dữ liệu cho báo cáo. |
| HT-KT-049 | Trường Mã nội bộ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Mã nội bộ trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s12dn.md#trường) | Giữ nguyên vì trường này chỉ được sử dụng để lấy dữ liệu cho báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s12dn.md](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s12dn.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
