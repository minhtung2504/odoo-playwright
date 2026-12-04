---
title: Chi tiết báo cáo kế toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.report.line
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Chi tiết báo cáo kế toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chi tiết báo cáo kế toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem chi tiết báo cáo kế toán theo các tiêu chí lọc và khoảng thời gian khác nhau.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Dòng chính báo lỗi khi dòng có cả con và giá trị nhóm hoặc dòng tự định nghĩa làm cha.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tạo bản ghi trong phân hệ kế toán khi thực hiện các thao tác liên quan đến báo cáo.

## Hỏi đáp nhanh

#### Chi tiết báo cáo kế toán: Khi tạo mới hệ thống tự động điền những thông tin nào?
Cách hỏi khác: Các trường tự động điền; Giá trị mặc định khi tạo mới
Hệ thống mặc định Hiển thị trên tài liệu in là True, Thời hạn là N/A, Trường ngày thời hạn là date_maturity, Căn cứ thời hạn là Tất cả, Hiển thị là True và Tham chiếu thời hạn là Ngày lập báo cáo. Xem mục Giá trị tự động điền.

#### Chi tiết báo cáo kế toán: Làm thế nào để tạo mới một bản ghi?
Cách hỏi khác: Các bước tạo mới; Cách tạo báo cáo mới
Người dùng truy cập menu Chi tiết báo cáo kế toán, nhấn nút tạo mới, nhập các thông tin bắt buộc gồm Tên, Mức độ, Thời hạn, Trường ngày thời hạn, Tham chiếu thời hạn và nhấn nút lưu. Xem mục Hướng dẫn thao tác.

#### Chi tiết báo cáo kế toán: Hệ thống tự động điền giá trị nào khi lưu chứng từ?
Cách hỏi khác: Lưu báo cáo kế toán thì trường nào tự cập nhật?; Khi lưu hệ thống tự điền gì?
Hệ thống tự động điền các trường Báo cáo chính, Mức độ và Nhóm theo người dùng khi lưu.
Xem mục Giá trị tự động điền.

#### Chi tiết báo cáo kế toán: Hệ thống có tạo bút toán kế toán khi thực hiện báo cáo không?
Cách hỏi khác: Báo cáo này có ghi sổ sang kế toán không?; Có tạo bút toán khi làm báo cáo không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Chi tiết báo cáo kế toán: Ai có quyền tạo và xóa báo cáo này?
Cách hỏi khác: Ai được quyền xóa báo cáo?; Ai có quyền tạo báo cáo này?
Nhóm quản lý kế toán có quyền đọc, ghi, tạo và xóa bản ghi. Nhóm chỉ xem được quyền đọc.
Xem mục Phân quyền.

#### Chi tiết báo cáo kế toán: Hệ thống có cho phép xóa báo cáo ở trạng thái nào không?
Cách hỏi khác: Có thể xóa báo cáo khi nào?; Trạng thái nào cho phép xóa báo cáo?
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.

Các danh mục cần khai báo trước:
*   Dòng chính
*   Hành động

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Xem chi tiết báo cáo kế toán.
- Xem báo cáo kế toán theo các tiêu chí lọc.
- Xem báo cáo kế toán theo các khoảng thời gian khác nhau.

## Hướng dẫn thao tác

1. Truy cập vào menu Chi tiết báo cáo kế toán.
2. Nhấn nút tạo mới.
3. Nhập các thông tin bắt buộc:
- Tên
- Mức độ
- Thời hạn
- Trường ngày thời hạn
- Tham chiếu thời hạn
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới bản ghi Chi tiết báo cáo kế toán với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xem chi tiết báo cáo kế toán

Người dùng thực hiện xem chi tiết báo cáo kế toán để kiểm tra dữ liệu.

1. Người dùng chọn xem chi tiết báo cáo kế toán.
2. Hệ thống hiển thị báo cáo kế toán dựa trên các tiêu chí lọc và khoảng thời gian người dùng chọn.
3. Người dùng xem các thông tin chi tiết trong báo cáo.

> **Lưu ý:** Các thông tin về trạng thái, bút toán Nợ/Có và các phân hệ liên quan như Kho, Dự án, Lương chưa được xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (18 trường); 10 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên dòng báo cáo. | Chuẩn Odoo |
| Biểu thức | Expressions | Các biểu thức tính toán cho báo cáo. | Chuẩn Odoo |
| Mức độ | Level | Mức độ phân cấp của dòng báo cáo. | Chuẩn Odoo |
| Dòng chính | Parent Line | Dòng cha của dòng báo cáo này. | Chuẩn Odoo |
| Nhóm theo | Group By | Nhóm các dòng con theo các trường chỉ định. | Chuẩn Odoo |
| Mã | Code | Mã định danh duy nhất cho dòng báo cáo. | Chuẩn Odoo |
| In trong trang mới | Print On New Page | When checked this line and everything after it will be printed on a new page. | Chuẩn Odoo |
| Hành động | Action | Hành động thực hiện khi nhấn vào dòng. | Chuẩn Odoo |
| Ẩn nếu là 0 | Hide if Zero | Ẩn dòng nếu tất cả các cột đều bằng 0. | Chuẩn Odoo |
| Mã số trên Báo cáo | Display Code | Mã hiển thị trên báo cáo. | Tùy chỉnh Xboss |
| Bao gồm Dòng trống? | Include Empty Row? | Thêm dòng trống dưới dòng này nếu không có dòng con. | Tùy chỉnh Xboss |
| Hiển thị trên tài liệu in | Show On Print Document | Hiển thị dòng này trên tài liệu in. | Tùy chỉnh Xboss |
| Thời hạn | Duration Term | Thời hạn của dòng báo cáo. | Tùy chỉnh Xboss |
| Trường ngày thời hạn | Duration Term Date Field | Trường ngày dùng để tính thời hạn. | Tùy chỉnh Xboss |
| Chiều hướng thời hạn | Duration Term Direction | Hướng so sánh dữ liệu cho thời hạn. | Tùy chỉnh Xboss |
| Căn cứ thời hạn | Duration Term Base On | Loại tài khoản làm căn cứ tính thời hạn. | Tùy chỉnh Xboss |
| Hiển thị | Visible | Trạng thái hiển thị của dòng báo cáo. | Tùy chỉnh Xboss |
| Tham chiếu thời hạn | Duration Term Reference | Điểm tham chiếu để kiểm tra thời hạn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Biểu thức | Người dùng nhập | - | - | Luôn sửa được |
| Mức độ | Tự tính | tự tính (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Dòng chính | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm theo | Người dùng nhập | - | - | Luôn sửa được |
| Mã | Người dùng nhập | - | - | Luôn sửa được |
| In trong trang mới | Người dùng nhập | - | - | Luôn sửa được |
| Hành động | Người dùng nhập | - | - | Luôn sửa được |
| Ẩn nếu là 0 | Người dùng nhập | - | - | Luôn sửa được |
| Mã số trên Báo cáo | Người dùng nhập | - | - | Luôn sửa được |
| Bao gồm Dòng trống? | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị trên tài liệu in | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Thời hạn | Người dùng nhập | mặc định N/A | Luôn bắt buộc | Luôn sửa được |
| Trường ngày thời hạn | Người dùng nhập | mặc định date_maturity | Luôn bắt buộc | Luôn sửa được |
| Chiều hướng thời hạn | Người dùng nhập | - | - | Luôn sửa được |
| Căn cứ thời hạn | Người dùng nhập | mặc định Tất cả | - | Luôn sửa được |
| Hiển thị | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Tham chiếu thời hạn | Người dùng nhập | mặc định Ngày lập báo cáo | Luôn bắt buộc | Luôn sửa được |

### Trường lựa chọn

Giá trị của Thời hạn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| N/A | - |
| 3 tháng hoặc ít hơn | Thời hạn ngắn |
| trên 3 tháng và dưới 12 tháng | Thời hạn trung hạn |
| trên 3 tháng | - |
| Gốc ban đầu là 3 tháng hoặc ít hơn và đã đáo hạn | - |
| 12 tháng hoặc ít hơn | - |
| Dài hạn (trên 12 tháng) | Thời hạn dài |

Giá trị của Chiều hướng thời hạn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Về quá khứ | Hướng thời gian quá khứ |
| Về tương lai | Hướng thời gian tương lai |

Giá trị của Căn cứ thời hạn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Tất cả | Bao gồm tất cả các loại |
| Không phải Ngân hàng và Tiền mặt | Không bao gồm Ngân hàng và Tiỉền mặt |
| Ngân hàng và tiền mặt | Nhóm Ngân hàng và Tiền mặt |

Giá trị của Tham chiếu thời hạn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Ngày lập báo cáo | Tính từ ngày lập báo cáo |
| Ngày chứng từ kế toán | Tính từ ngày chứng từ kế toán |

## Giá trị tự động điền

Lúc tạo mới:
- Hiển thị trên tài liệu in: mặc định True
- Thời hạn: mặc định N/A
- Trường ngày thời hạn: mặc định date_maturity
- Căn cứ thời hạn: mặc định Tất cả
- Hiển thị: mặc định True
- Tham chiếu thời hạn: mặc định Ngày lập báo cáo

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Báo cáo chính, Mức độ, Nhóm theo người dùng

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
| Lưu thay đổi Dòng chính | "A line cannot have both children and a groupby value (line '%s')." | [?] |
| Lưu thay đổi Dòng chính | "Line "%s" defines itself as its parent." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A report line with the same code already exists." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

Người dùng có thể thực hiện các thao tác chỉnh sửa hoặc xóa trên Chi tiết báo cáo kế toán dựa trên trạng thái của chứng từ.

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Tất cả các trường | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Thêm và xóa
Chưa xác định [?] khi nào có thể thêm hoặc xóa.

Xóa chứng từ
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện các thao tác liên quan đến Chi tiết báo cáo kế toán, hệ thống thực hiện tạo mới bản ghi trong phân hệ kế toán.

Chi tiết báo cáo kế toán
Hệ thống tạo bản ghi Chi tiết báo cáo kế toán khi thực hiện các thao tác liên quan đến báo cáo.
*   Trạng thái: Chưa xác định [?]
*   Bút toán: Chưa xác định [?]

> **Lưu ý:** Các thông tin về bút toán Nợ/Có, trạng thái cụ thể và các phân hệ khác như Kho, Dự án, Lương chưa được xác định từ dữ liệu hiện có.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và mẫu dữ liệu có trường công ty. Hiện tại, mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Quy tắc toàn cục yêu cầu tất cả điều kiện phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một điều kiện thỏa mãn. Nhóm quản lý kế toán có quyền đọc, ghi, tạo và xóa bản ghi, trong khi nhóm chỉ xem được quyền đọc. Các quyền này được kế thừa từ các nhóm cấp dưới.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò cụ thể của từng nhóm chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Biểu thức | Danh sách dòng con của chứng từ | Chi tiết báo cáo kế toán |
| Dòng phụ | Danh sách dòng con của chứng từ | Chi tiết báo cáo kế toán |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-054 | ... | ... | Cao | ... | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_line.md#chuỗi-hàm-và-ghi-đè) | ... |
| HT-KT-055 | Hệ thống có chứa các dòng chú thích lập trình và lệnh in dữ liệu trong mã nguồn. | Không ảnh hưởng đến nghiệp vụ và dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là ghi chú của lập trình viên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_report_line.md](../../_tech/ke_toan_tai_chinh/account_report_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
