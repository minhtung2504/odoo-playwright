---
title: Tài liệu điện tử cho account.move
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.edi.document
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Tài liệu điện tử cho account.move

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Only one edi document by move by format
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tài liệu điện tử cho account.move: Chứng từ này có thể xóa được ở trạng thái nào?
Cách hỏi khác: Xóa chứng từ ở trạng thái nào; Điều kiện xóa chứng từ
Chứng từ có thể xóa được ở các trạng thái Cần gửi, Đã gửi, Chờ hủy và Đã hủy.
Xem mục Xóa chứng từ

#### Tài liệu điện tử cho account.move: Hệ thống báo lỗi gì khi lưu chứng từ?
Cách hỏi khác: Lỗi lưu chứng từ; Thông báo lỗi lưu
Hệ thống báo lỗi "Only one edi document by move by format".
Xem mục Quy tắc chặn

#### Tài liệu điện tử cho account.move: Có thể sửa chứng từ ở trạng thái Đã gửi không?
Cách hỏi khác: Sửa chứng từ Đã gửi; Cho phép sửa trạng thái Đã gửi
Có, hệ thống cho phép sửa được ở trạng thái Đã gửi.
Xem mục Sửa và xóa theo trạng thái

#### Tài liệu điện tử cho account.move: Hệ thống kiểm tra điều kiện gì trước khi tạo mới?
Cách hỏi khác: Điều kiện tạo mới; Kiểm tra trước khi tạo
Hệ thống kiểm tra tài khoản phải có số sê-ri hóa đơn điện tử Việt Nam. Nếu thiếu hệ thống báo lỗi "You must configure VN E-Invoice serial in Account Journal to create VN E-Invoice document."
Xem mục Tạo mới

#### Tài liệu điện tử cho account.move: Các trạng thái của chứng từ này gồm những gì?
Cách hỏi khác: Các trạng thái chứng từ; Quy trình trạng thái
Chứng từ có các trạng thái: Cần gửi, Đã gửi, Chờ hủy và Đã hủy.
Xem mục Quy trình

#### Tài liệu điện tử cho account.move: Ai có quyền xem và chỉnh sửa chứng từ EDI?
Cách hỏi khác: Ai được quyền xem chứng từ EDI?; Phân quyền cho chứng từ EDI như thế nào?
Người dùng thuộc nhóm kế toán có quyền xem, tạo, sửa và xóa chứng từ EDI. Người dùng thuộc nhóm người dùng cơ bản chỉ có quyền xem chứng từ EDI.
Xem mục Phân quyền.

#### Tài liệu điện tử cho account.move: Hệ thống yêu cầu gì khi tạo mới chứng từ?
Cách hỏi khác: Điều kiện tạo mới chứng từ là gì?
Tài khoản phải có số sê-ri hóa đơn điện tử Việt Nam. Nếu thiếu hệ thống báo lỗi "You must configure VN E-Invoice serial in Account Journal to create VN E-Invoice document."
Xem mục Nút bấm và chức năng.

#### Tài liệu điện tử cho account.move: Hệ thống kiểm tra gì khi tạo mới?
Cách hỏi khác: Quy trình kiểm tra khi tạo mới là gì?
Hệ thống kiểm tra các chứng từ có định dạng hóa đơn điện tử Việt Nam và kiểm tra xem các chứng từ này có tài khoản đi kèm với số sê-ri hóa đơn điện tử hay không. Nếu không có hệ thống dừng quá trình và báo lỗi.
Xem mục Nút bấm và chức năng.

#### Tài liệu điện tử cho account.move: Trạng thái nào cho phép chỉnh sửa chứng từ?
Cách hỏi khác: Sửa chứng từ ở trạng thái nào?
Người dùng có thể sửa chứng từ ở tất cả các trạng thái: Cần gửi, Đã gửi, Chờ hủy và Đã hủy.
Xem mục Sửa và xóa theo trạng thái.

#### Tài liệu điện tử cho account.move: Có giá trị nào tự động điền không?
Cách hỏi khác: Có trường nào tự động điền không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có
Danh mục cần khai báo trước: không có
Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Cần gửi -> Đã gửi / Chờ hủy -> Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Cần gửi | Đã gửi | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Cần gửi | Chờ hủy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chờ hủy | Đã hủy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho mục "Tài liệu điện tử cho account.move" không chứa thông tin về nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, nội dung này chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới tài liệu điện tử

Người dùng tạo mới chứng từ có định dạng hóa đơn điện tử Việt Nam. Hệ thống kiểm tra tài khoản đi kèm với số sê-ri hóa đơn điện tử. Nếu tài khoản thiếu số sê-ri hóa đơn điện tử, hệ thống dừng quá trình tạo mới và báo lỗi "You must configure VN E-Invoice serial in Account Journal to create VN E-Invoice document."

Số liệu minh họa:
- Số hóa đơn: [?]
- Ngày hóa đơn: [?]
- Số tiền: [?]
- Tài khoản: [?]

Trạng thái:
- Trạng thái ban đầu: Cần gửi
- Trạng thái sau khi tạo: Cần gửi

Dữ liệu tự điền:
- Chưa xác định [?]

Chứng từ được sinh:
- Chưa xác định [?]

Bút toán:
- Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 6 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Lỗi | Error | Hiển thị nội dung lỗi phát sinh trong quá trình xử lý hóa đơn điện tử. | Chuẩn Odoo |
| Mức độ chặn | Blocking Level | Xác định mức độ ảnh hưởng của lỗi đến việc xử lý hóa đơn. | Chuẩn Odoo |
| Định dạng tên | Format Name | - | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Lỗi | Người dùng nhập | - | - | Luôn sửa được |
| Mức độ chặn | Người dùng nhập | - | - | Luôn sửa được |
| Định dạng tên | Tự lấy | lấy từ Định dạng Edi | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Mức độ chặn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thông tin | Hiển thị thông báo |
| Cảnh báo | Nhập liệu bị hạn chế |
| Lỗi | Ngăn chặn hành vi |

## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Tài khoản phải có số sê-ri hóa đơn điện tử Việt Nam. Thiếu thì hệ thống báo "You must configure VN E-Invoice serial in Account Journal to create VN E-Invoice document."
- Các bước xử lý:
  1. Hệ thống kiểm tra các chứng từ có định dạng hóa đơn điện tử Việt Nam.
  2. Hệ thống kiểm tra xem các chứng từ này có tài khoản đi kèm với số sê-ri hóa đơn điện tử hay không.
  3. Nếu không có số sê-ri hóa đơn điện tử, hệ thống dừng quá trình tạo mới và báo lỗi.
- Dữ liệu tự lấy: không có
- Kết quả: không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "Only one edi document by move by format" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Cần gửi | Đã gửi | Chờ hủy | Đã hủy |
| - | Sửa được | Sửa được | Sửa được | Sửa được |
| **Trạng thái** | Sửa được | Sửa được | Sửa được | Sửa được |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

Xóa chứng từ

*   Chứng từ chỉ có thể xóa được ở trạng thái Cần gửi, Đã gửi, Chờ hủy và Đã hủy.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống có cấu hình chạy tự động cho nghiệp vụ EDI: Perform web services operations.

Cấu hình chạy tự động
- Tên nghiệp vụ: EDI: Perform web services operations
- Tần suất: 1 ngày
- Trạng thái hoạt động: Không hoạt động
- Bản ghi tác động: Chưa xác định [?]
- Hành động tự động: Chưa xác định [?]
- Xử lý lỗi: Chưa xác định [?]
- Cấu hình khi cài: theo cấu hình khi cài [?]

Hành động tự động
Không có.

Email
Không có.

Việc cần làm
Không có.

Ghi theo dõi trên chứng từ
Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Billing | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty, nhưng hiện tại hệ thống không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để xử lý tác vụ hệ thống. Người dùng thuộc nhóm kế toán có quyền xem, tạo, sửa và xóa chứng từ EDI. Người dùng thuộc nhóm người dùng cơ bản chỉ có quyền xem chứng từ EDI. Các vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_edi_document.md](../../_tech/ke_toan_tai_chinh/account_edi_document.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
