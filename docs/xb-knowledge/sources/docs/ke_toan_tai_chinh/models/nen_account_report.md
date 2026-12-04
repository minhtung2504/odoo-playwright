---
title: Báo cáo kế toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.report
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Báo cáo kế toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Báo cáo kế toán dùng để quản lý và xem các báo cáo kế toán.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới, xem, chỉnh sửa và xóa báo cáo kế toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Báo cáo gốc, Dòng, Phần, Trạng thái khả dụng hoặc khi xóa báo cáo có biến thể.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Báo cáo kế toán: Tại sao hệ thống báo lỗi khi lưu thay đổi Dòng?
Cách hỏi khác: Lỗi lưu dòng báo cáo; Tại sao không lưu được dòng?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Báo cáo kế toán: Tại sao hệ thống báo lỗi khi lưu thay đổi Phần?
Cách hỏi khác: Lỗi lưu phần báo cáo; Tại sao không lưu được phần?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Báo cáo kế toán: Tại sao hệ thống báo lỗi khi lưu thay đổi Trạng thái khả dụng và Quốc gia?
Cách hỏi khác: Lỗi lưu trạng thái khả dụng; Tại sao không lưu được quốc gia?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Báo cáo kế toán: Khi đổi Trạng thái khả dụng, hệ thống tự động điền thông tin gì?
Cách hỏi khác: Đổi trạng thái khả dụng thì hệ thống điền gì?
Hệ thống tự động điền thông tin vào trường Quốc gia.
Xem mục Giá trị tự động điền.

#### Báo cáo kế toán: Khi tạo mới báo cáo, các trường nào được hệ thống mặc định điền giá trị?
Cách hỏi khác: Các trường mặc định khi tạo mới báo cáo; Giá trị mặc định khi tạo mới?
Hệ thống mặc định điền Đang hoạt động là True, Rounding Unit Filter là True, Lọc theo tài khoản là False, Bộ lọc nâng cao là False, Bật cho phép lọc theo dự án là False, Lọc theo cấp tài khoản là False, Lọc theo tài sản là False, Lọc theo nhóm tài sản là False, Lọc theo sản phẩm là False.
Xem mục Giá trị tự động điền.

#### Báo cáo kế toán: Khi thay đổi Trạng thái khả dụng thì hệ thống làm gì?
Cách hỏi khác: Đổi trạng thái khả dụng thì trường nào tự nhảy?; thay đổi trạng thái khả dụng có tự điền gì không?
Hệ thống tự động điền Quốc gia khi người dùng đổi Trạng thái khả dụng trên form. Xem mục Giá trị tự động điền.

#### Báo cáo kế toán: Ai có quyền xem và chỉnh sửa báo cáo kế toán?
Cách hỏi khác: Ai được quyền xem báo cáo?; quyền hạn của nhóm Quản trị kế toán và Chỉ xem báo cáo kế toán là gì?
Người dùng thuộc nhóm Quản trị kế toán có quyền xem, tạo, sửa và xóa bản ghi báo cáo kế toán. Người dùng thuộc nhóm Chỉ xem báo cáo kế toán chỉ có quyền xem. Xem mục Phân quyền.

#### Báo cáo kế toán: Hệ thống lấy dữ liệu từ những loại chứng từ nào khi xuất báo cáo?
Cách hỏi khác: Xuất báo cáo lấy dữ liệu từ đâu?; các loại chứng từ nào liên quan đến báo cáo?
Hệ thống lấy dữ liệu dòng cho các loại chứng từ: l10n_vn.c119.01gtgt, l10n_vn.c119.02gtgt, l10n_vn.s03adn, l10n_vn.s03bdn, l10n_vn.s08dn, l10n_vn.s38dn. Xem mục Liên kết phân hệ khác.

#### Báo cáo kế toán: Hệ thống có thực hiện hành động gì với sổ cái không?
Cách hỏi khác: Có mở sổ cái không?; hệ thống có tác động gì đến sổ cái?
Hệ thống thực hiện hành động mở sổ cái theo tài khoản cho loại chứng từ l10n_vn.s38dn. Xem mục Liên kết phân hệ khác.

#### Báo cáo kế toán: Hệ thống có tự động tạo thẻ tài khoản không?
Cách hỏi khác: Có tạo thẻ tài khoản không?; cập nhật dữ liệu có tạo thẻ tài khoản không?
Hệ thống thực hiện ghi hoặc tạo Thẻ Tài khoản khi cập nhật dữ liệu. Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Accounting Reports để quản lý và xem các báo cáo kế toán.

Các danh mục cần khai báo trước khi sử dụng:
*   Báo cáo gốc
*   Quốc gia
*   Chỉ lấy theo nhóm phân tích

Cách cấp số chứng từ: không có.

## Quy trình

Báo cáo kế toán không có trường trạng thái.

Các bước chính của chức năng:
- Tạo báo cáo kế toán mới.
- Xem báo cáo kế toán.
- Chỉnh sửa báo cáo kế toán.
- Xóa báo cáo kế toán.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu [?] để chọn chức năng tạo mới báo cáo kế toán.
2. Nhập thông tin vào trường Tên.
3. Nhấn nút [?].

Kết quả: Hệ thống tạo mới bản ghi báo cáo kế toán với thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản xuất báo cáo từ chứng từ khác

Người dùng thực hiện hành động xuất báo cáo để lấy dữ liệu từ các loại chứng từ khác như `l10n_vn.c119.01gtgt`, `l10n_vn.c119.02gtgt`, `l10n_vn.s03adn`, `l10n_vn.s03bdn`, `l10n_vn.s08dn`, `l10n_vn.s38dn`.

Hệ thống thực hiện các bước sau:
1. Hệ thống lấy dữ liệu dòng từ các loại chứng từ trên để đưa vào báo cáo.
2. Hệ thống thực hiện hành động mở sổ cái theo tài khoản cho loại chứng từ `l10n_vn.s38dn`.
3. Hệ thống thực hiện ghi hoặc tạo Thẻ Tài khoản khi cập nhật dữ liệu.

Các thông tin về trạng thái chứng từ, bút toán Nợ/Có cụ thể hoặc các loại phiếu kho, dự án, lương chưa xác định [?].

> **Lưu ý:** Hệ thống tự động lấy dữ liệu dòng từ các loại chứng từ liên quan khi thực hiện hành động xuất báo cáo.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (43 trường); 12 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Đặt tên cho báo cáo. | Chuẩn Odoo |
| Số thứ tự | Sequence | Sắp xếp thứ tự hiển thị của báo cáo. | Chuẩn Odoo |
| Dòng | Lines | Danh sách các dòng trong báo cáo. | Chuẩn Odoo |
| Cột | Columns | Danh sách các cột trong báo cáo. | Chuẩn Odoo |
| Báo cáo gốc | Root Report | Chọn báo cáo gốc để làm biến thể. | Chuẩn Odoo |
| Hệ thống tài khoản | Chart of Accounts | Chọn mẫu hệ thống tài khoản. | Chuẩn Odoo |
| Quốc gia | Country | Chọn quốc gia áp dụng báo cáo. | Chuẩn Odoo |
| Trạng thái khả dụng | Availability | Thiết lập điều kiện hiển thị báo cáo. | Chuẩn Odoo |
| Tải thêm hạn mức | Load More Limit | - | Chuẩn Odoo |
| Ngày mở mặc định | Default Opening | Chọn ngày mở mặc định cho bộ lọc. | Chuẩn Odoo |
| Phạm vi ngày | Date Range | Bật lọc báo cáo theo phạm vi ngày. | Chuẩn Odoo |
| Bút toán nháp | Draft Entries | Bật hiển thị các bút toán nháp. | Chuẩn Odoo |
| Bút toán chưa đối chiếu | Unreconciled Entries | Bật lọc các bút toán chưa đối chiếu. | Chuẩn Odoo |
| Mở tất cả | Unfold All | Bật hiển thị tất cả các dòng. | Chuẩn Odoo |
| So sánh kỳ | Period Comparison | Bật so sánh giữa các kỳ. | Chuẩn Odoo |
| So sánh tăng trưởng | Growth Comparison | Bật so sánh mức độ tăng trưởng. | Chuẩn Odoo |
| Sổ nhật ký | Journals | Bật lọc báo cáo theo sổ nhật ký. | Chuẩn Odoo |
| Bộ lọc phân tích | Analytic Filter | Bật lọc báo cáo theo dữ liệu phân tích. | Chuẩn Odoo |
| Nhóm tài khoản | Account Groups | Chọn nhóm tài khoản để lọc. | Chuẩn Odoo |
| Loại tài khoản | Account Types | Chọn loại tài khoản để lọc. | Chuẩn Odoo |
| Đối tác | Partners | Bật lọc báo cáo theo đối tác. | Chuẩn Odoo |
| Rounding Unit Filter | Rounding Unit Filter | Allow the user to switch how monetary amounts are displayed on this report: with decimals, rounded to units, to thousands, or to millions (e.g. '1 234 567,89 $' / '1 234 568 $' / '1 235 K$' / '1 M$'). | Tùy chỉnh Xboss |
| Hiển thị mã dòng | Show Line Code | Bật hiển thị mã dòng trên báo cáo. | Tùy chỉnh Xboss |
| Hiển thị cột thuyết minh | Show Line Explanation | Bật hiển thị cột thuyết minh trên báo cáo. | Tùy chỉnh Xboss |
| Bộ lọc tìm kiếm | Search Filter | B.ắt hiện ô tìm kiếm nhanh cho dòng. | Tùy chỉnh Xboss |
| Hậu tố hàm Python cho các dòng tùy chỉnh | Python Function Suffix for Customs Lines | - | Tùy chỉnh Xboss |
| Mẫu tên dòng tùy chỉnh | Template for Custom Line Name | Thiết lập mẫu tên cho các dòng tùy chỉnh. | Tùy chỉnh Xboss |
| Mẫu tiêu đề báo cáo Tùy chỉnh | Custom Report Header Template | Thiết lập mẫu tiêu đề báo cáo tùy chỉnh. | Tùy chỉnh Xboss |
| Mẫu tùy nội dung báo cáo Tùy chỉnh | Custom Report Body Template | Thiết lập mẫu nội dung báo cáo tùy chỉnh. | Tùy chỉnh Xboss |
| Mẫu chân trang báo cáo Tùy chỉnh | Custom Report Footer Template | Thiết lập mẫu chân trang báo cáo tùy chỉnh. | Tùy chỉnh Xboss |
| Tham chiếu | Reference | - | Tùy chỉnh Xboss |
| Lọc theo tài khoản | Filter Accounts | Bật lọc báo cáo theo tài khoản. | Tùy chỉnh Xboss |
| Miền lọc tài khoản | Filter Accounts Domain | Thiết lập miền lọc cho tài khoản. | Tùy chỉnh Xboss |
| Mẫu in | File Template | Tải lên mẫu in báo cáo. | Tùy chỉnh Xboss |
| Tên mẫu tin | File Name | Đặt tên cho tệp mẫu in. | Tùy chỉnh Xboss |
| Bộ lọc nâng cao | Advanced Filter | Bật yêu cầu nhấn nút Áp dụng để lọc. | Tùy chỉnh Xboss |
| Bật cho phép lọc theo dự án | Filter Projects | Bật cho phép lọc báo cáo theo dự án. | Tùy chỉnh Xboss |
| Lọc theo cấp tài khoản | Filter Account Level | Bật lọc báo cáo theo cấp tài khoản. | Tùy chỉnh Xboss |
| Ẩn Tiêu đề phụ | Hide Subheaders | Ẩn các tiêu đề phụ trên báo cáo. | Tùy chỉnh Xboss |
| Chỉ lấy theo nhóm phân tích | Filter By Analytic Plan | Chọn nhóm phân tích để lọc dữ liệu. | Tùy chỉnh Xboss |
| Lọc theo tài sản | Filter Assets | Lọc danh sách tài sản. | Tùy chỉnh Xboss |
| Lọc theo nhóm tài sản | Filter Asset Categories | Lọc danh sách theo nhóm tài sản. | Tùy chỉnh Xboss |
| Lọc theo sản phẩm | Filter Products | Lọc danh sách theo sản phẩm. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Số thứ tự | Người dùng nhập | - | - | Luôn sửa được |
| Dòng | Người dùng nhập | - | - | Luôn sửa được |
| Cột | Người dùng nhập | - | - | Luôn sửa được |
| Báo cáo gốc | Người dùng nhập | - | - | Luôn sửa được |
| Hệ thống tài khoản | Người dùng nhập | - | Khi Trạng thái khả dụng là Hệ thống tài khoản phù hợp | Luôn sửa được |
| Quốc gia | Người dùng nhập | điền khi đổi Trạng thái khả dụng | Khi Trạng thái khả dụng là Khớp quốc gia | Luôn sửa được |
| Trạng thái khả dụng | Tự tính | tự tính từ Báo cáo gốc, Quốc gia (có lưu) | - | Luôn sửa được |
| Tải thêm hạn mức | Người dùng nhập | - | - | Luôn sửa được |
| Ngày mở mặc định | Tự tính | - | - | Luôn sửa được |
| Phạm vi ngày | Tự tính | - | - | Luôn sửa được |
| Bút toán nháp | Tự tính | - | - | Luôn sửa được |
| Bút toán chưa đối chiếu | Tự tính | - | - | Luôn sửa được |
| Mở tất cả | Tự tính | - | - | Luôn sửa được |
| So sánh kỳ | Tự tính | - | - | Luôn sửa được |
| So sánh tăng trưởng | Tự tính | - | - | Luôn sửa được |
| Sổ nhật ký | Tự tính | - | - | Luôn sửa được |
| Bộ lọc phân tích | Tự tính | - | - | Luôn sửa được |
| Nhóm tài khoản | Tự tính | - | - | Luôn sửa được |
| Loại tài khoản | Tự tính | - | - | Luôn sửa được |
| Đối tác | Tự tính | - | - | Luôn sửa được |
| Rounding Unit Filter | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Hiển thị mã dòng | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị cột thuyết minh | Người dùng nhập | - | - | Luôn sửa được |
| Bộ lọc tìm kiếm | Người dùng nhập | - | - | Luôn sửa được |
| Hậu tố hàm Python cho các dòng tùy chỉnh | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu tên dòng tùy chỉnh | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu tiêu đề báo cáo Tùy chỉnh | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu tùy nội dung báo cáo Tùy chỉnh | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu chân trang báo cáo Tùy chỉnh | Người dùng nhập | - | - | Luôn sửa được |
| Tham chiếu | Người dùng nhập | - | - | Luôn sửa được |
| Lọc theo tài khoản | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Miền lọc tài khoản | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu in | Người dùng nhập | - | - | Luôn sửa được |
| Tên mẫu tin | Người dùng nhập | - | - | Luôn sửa được |
| Bộ lọc nâng cao | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Bật cho phép lọc theo dự án | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Lọc theo cấp tài khoản | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Ẩn Tiêu đề phụ | Người dùng nhập | - | - | Luôn sửa được |
| Chỉ lấy theo nhóm phân tích | Người dùng nhập | - | - | Luôn sửa được |
| Lọc theo tài sản | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Lọc theo nhóm tài sản | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Lọc theo sản phẩm | Người dùng nhập | mặc định False | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái khả dụng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khớp quốc gia | - |
| Hệ thống tài khoản phù hợp | - |
| Luôn luôn | - |

Giá trị của Ngày mở mặc định:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Năm nay | - |
| Quý này | - |
| Tháng này | - |
| Hôm nay | - |
| Tháng trước | - |
| Quý trước | - |
| Năm trước | - |
| Kỳ thuế này | - |
| Kỳ thuế cuối cùng | - |

Giá trị của Nhóm tài khoản:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Được bật theo mặc định | - |
| Tuỳ chọn | - |
| Không bao giờ | - |

Giá trị của Loại tài khoản:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phải trả và phải thu | - |
| Phải trả | - |
| Phải thu | - |
| Vô hiệu hoá | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Rounding Unit Filter: mặc định True
- Lọc theo tài khoản: mặc định False
- Bộ lọc nâng cao: mặc định False
- Bật cho phép lọc theo dự án: mặc định False
- Lọc theo cấp tài khoản: mặc định False
- Lọc theo tài sản: mặc định False
- Lọc theo nhóm tài sản: mặc định False
- Lọc theo sản phẩm: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Trạng thái khả dụng: hệ thống điền Quốc gia

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Báo cáo tổng hợp, Trạng thái khả dụng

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
| Lưu thay đổi Báo cáo gốc | "Only a report without a root report of its own can be selected as root report." | [?] |
| Lưu thay đổi Dòng | "Line "%s" defines line "%s" as its parent, but appears before it in the report. The parent must always come first." | [?] |
| Lưu thay đổi Phần | "The sections defined on a report cannot have sections themselves." | [?] |
| Lưu thay đổi Trạng thái khả dụng, Quốc gia | "The Availability is set to 'Country Matches' but the field Country is not set." | [?] |
| Lưu | "You can't delete a report that has variants." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tất cả các trường | Chưa xác định [?] | Chưa xác định [?] |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện hành động xuất báo cáo, hệ thống thực hiện các thao tác liên kết với các loại chứng từ khác sau:

Chứng từ liên quan
*   Chứng từ khác (l10n_vn.c119.01gtgt): Hệ thống lấy dữ liệu dòng cho chứng từ này.
*   Chứng từ khác (l10n_vn.c119.02gtgt): Hệ thống lấy dữ liệu dòng cho chứng từ này.
*   Chứng từ khác (l10n_vn.s03adn): Hệ thống lấy dữ liệu dòng cho chứng từ này.
*   Chứng từ khác (l10n_vn.s03bdn): Hệ thống lấy dữ liệu dòng cho chứng từ này.
*   Chứng từ khác (l10n_vn.s08dn): Hệ thống lấy dữ liệu dòng cho chứng từ này.
*   Chứng từ khác (l10n_vn.s38dn): Hệ thống lấy dữ liệu dòng cho chứng từ này.

Các hành động hệ thống
*   Hệ thống thực hiện hành động xuất báo cáo liên quan đến các loại chứng từ: `l10n_vn.c119.01gtgt`, `l10n_vn.c119.02gtgt`, `l10n_vn.s03adn`, `l10n_vn.s03bdn`, `l10n_vn.s08dn`, `l10n_vn.s38dn`.
*   Hệ thống thực hiện hành động mở sổ cái theo tài khoản cho loại chứng từ `l10n_vn.s38dn`.
*   Hệ thống thực hiện ghi hoặc tạo Thẻ Tài khoản khi cập nhật dữ liệu.

Các thông tin về trạng thái chứng từ, bút toán Nợ/Có cụ thể hoặc các loại phiếu kho, dự án, lương chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị kế toán có quyền xem, tạo, sửa và xóa bản ghi báo cáo kế toán. Người dùng thuộc nhóm Chỉ xem báo cáo kế toán chỉ có quyền xem.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có trường công ty trên mẫu báo cáo kế toán và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Một số chức năng thực hiện vượt phân quyền như xem báo cáo có thể kiểm soát, mở dòng, chuẩn bị ngữ cảnh PDF và lấy dữ liệu báo cáo tùy chỉnh.

Vai trò Quản trị kế toán có thể thực hiện các hành động quản trị báo cáo. Vai trò Chỉ xem báo cáo kế toán chỉ có quyền xem dữ liệu.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dòng | Danh sách dòng con của chứng từ | Chi tiết báo cáo kế toán |
| Cột | Danh sách dòng con của chứng từ | Cột báo cáo kế toán |
| Biến thể | Danh sách dòng con của chứng từ | Báo cáo kế toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_report.md](../../_tech/ke_toan_tai_chinh/account_report.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
