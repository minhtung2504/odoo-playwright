---
title: Tùy chọn in Tóm tắt phê duyệt (thử)
linh_vuc: Kế toán & Tài chính
loai: wizard
model: xb.approval.summary.print.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Tùy chọn in Tóm tắt phê duyệt (thử)

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Người dùng chọn chứng từ cần in và nhấn nút Print Summary PDF hoặc Download PDF Preview để xem trước hoặc tải xuống bản xem trước của tóm tắt phê duyệt.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Print Summary PDF và nút Download PDF Preview được sử dụng để sinh báo cáo và tải xuống tệp PDF.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Source PDF nếu trang bắt đầu nhỏ hơn 1 hoặc trang kết thúc trước trang bắt đầu.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tùy chọn in Tóm tắt phê duyệt (thử): Làm thế nào để tải về bản xem trước của tóm tắt phê duyệt?
Cách hỏi khác: Cách tải bản xem trước; Tải xuống bản xem trước của tóm tắt phê duyệt như thế nào?
Nhấn nút Download PDF Preview để tải về máy. Xem mục In Tóm tắt phê duyệt (thử).

#### Tùy chọn in Tóm tắt phê duyệt (thử): Tại sao không thể thực hiện các thao tác liên quan đến in?
Cách hỏi khác: Tại sao không in được?; Tại sao không thực hiện được thao tác?
Người dùng phải nhập đầy đủ các trường Yêu cầu và Bố cục PDF nguồn trước khi thực hiện. Xem mục In Tóm tắt phê duyệt (thử).

#### Tùy chọn in Tóm tắt phê duyệt (thử): Tại sao hệ thống báo lỗi khi lưu thay đổi Source PDF?
Cách hỏi khác: Tại sao báo lỗi Source PDF?; Lỗi Source PDF là gì?
Hệ thống báo lỗi nếu trang bắt đầu nhỏ hơn 1 hoặc trang kết thúc trước trang bắt đầu. Xem mục Quy tắc chặn.

#### Tùy chọn in Tóm tắt phê duyệt (thử): Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Những trường nào tự động điền?; Trường nào mặc định khi tạo mới?
Các trường bao gồm Thu phóng xem trước (100%), Cỡ chữ thân (12.0), Hiện PDF nguồn trong xem trước (True), Bố cục PDF nguồn (Cổ điển), Cắt lề trắng (True), DPI xem trước nguồn (0.0), Source PDF: all pages (True), Source PDF from page (1), Source PDF through page (0), Ẩn tóm tắt điều hành (False), Ẩn biên bản trao đổi (False), Khoảng cách biên bản gọn (False) và Yêu cầu. Xem mục Giá trị tự động điền.

#### Tùy chọn in Tóm tắt phê duyệt (thử): Nút Download PDF Preview thực hiện chức năng gì?
Cách hỏi khác: Nút Download PDF Preview làm gì?; Chức năng của nút Download PDF Preview?
Hệ thống kiểm tra yêu cầu tải xuống từ trình duyệt, lấy cấu hình từ cửa sổ tùy chọn in của trình thuật sĩ, xác định báo cáo dựa trên định danh action_report_xb_approval_summary và thực thi lệnh tải xuống tệp PDF. Xem mục Nút bấm và chức năng.

#### Tùy chọn in Tóm tắt phê duyệt (thử):
Cách hỏi khác: Làm sao để tải về bản xem trước của tóm tắt phê duyệt?; Cách tải xuống bản xem trước?
Nhấn nút Download PDF Preview để tải về máy. Xem mục In Tóm tắt phê duyệt (thử).

#### Tùy chọn in Tóm tắt phê duyệt (thử):
Cách hỏi khác: Cần chuẩn bị gì trước khi in tóm tắt phê duyệt?; Những trường nào bắt buộc phải nhập?
Người dùng phải nhập các trường Yêu cầu và Bố cục PDF nguồn trước khi thực hiện các thao tác liên quan. Xem mục In Tóm tắt phê duyệt (thử).

#### Tùy chọn in Tóm tắt phê duyệt (thử):
Cách hỏi khác: Ai có quyền in báo cáo phê duyệt?; Ai được phép thực hiện chức năng này?
Người dùng thuộc nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa đối với mẫu in báo cáo phê duyệt. Xem mục Phân quyền.

#### Tùy chọn in Tóm tắt phê duyệt (thử):
Cách hỏi khác: Các trường nào tự động điền khi tạo mới?; Giá trị mặc định của các trường là gì?
Các trường như Thu phóng xem trước mặc định 100%, Cỡ chữ thân mặc định 12.0, và Hiện PDF nguồn trong xem trước mặc định True sẽ tự điền lúc tạo mới. Xem mục Giá trị tự động điền.

#### Tùy chọn in Tóm tắt phê duyệt (thử):
Cách hỏi khác: Có thể sửa trường Yêu cầu không?; Cho phép chỉnh sửa trường Yêu cầu không?
Không thể chỉnh sửa trực tiếp trường Yêu cầu. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước:
- Yêu cầu

Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng:

1. Người dùng chọn chứng từ cần in.
2. Người dùng nhấn nút Download PDF Preview để xem trước hoặc tải xuống bản xem trước của tóm tắt phê duyệt.
3. Người dùng nhấn nút Print Summary PDF để in tóm tắt phê duyệt.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### In Tóm tắt phê duyệt (thử)

1. Chọn chứng từ cần in.
2. Nhấn nút Print Summary PDF.
3. Hệ thống hiển thị tệp PDF.
4. Nhấn nút Download PDF Preview để tải về máy.

> **Lưu ý:** Các trường **Yêu cầu** và **Bố cục PDF nguồn** là các trường bắt buộc phải nhập trước khi thực hiện các thao tác liên quan.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xem trước tóm tắt phê duyệt
Người dùng chọn chứng từ và nhấn nút Download PDF Preview. Hệ thống lấy cấu hình từ cửa sổ tùy chọn in của trình thuật sĩ để xác định báo cáo dựa trên định danh `action_report_xb_approval_summary`. Hệ thống gộp ngữ cảnh hiện tại với các tùy chọn từ trình thuật sĩ bao gồm danh sách ID hoạt động, ID hoạt động và cấu hình in tóm tắt để thực thi lệnh tải xuống tệp PDF thông qua trình duyệt. Kết quả là sinh báo cáo ở trạng thái chưa xác định [?].

### Kịch bản in tóm tắt phê duyệt
Người dùng chọn chứng từ và nhấn nút Print Summary PDF. Hệ thống lấy các tùy chọn từ cửa sổ wizard để thiết lập ngữ cảnh in. Hệ thống xác định báo cáo dựa trên định danh hành động báo cáo tổng hợp phê duyệt. Hệ thống chuẩn bị dữ liệu in bao gồm danh sách ID đang chọn, ID hiện tại và model yêu cầu phê duyệt. Hệ thống gửi yêu cầu tải xuống tệp PDF thông qua trình duyệt. Kết quả là sinh chứng từ ở trạng thái chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (14 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Yêu cầu | Request | Liên kết với yêu cầu phê duyệt. | Tùy chỉnh Xboss |
| Thu phóng xem trước | Preview zoom | Điều chỉnh kích thước hiển thị của khung xem trước. | Tùy chỉnh Xboss |
| Cỡ chữ thân (pt) | Body font (pt) | Thiết lập cỡ chữ cho nội dung báo cáo. | Tùy chỉnh Xboss |
| Hiện PDF nguồn trong xem trước | Show source PDF in preview | Hiển thị hoặc ẩn nội dung PDF nguồn trong khung xem trước. | Tùy chỉnh Xboss |
| Bố cục PDF nguồn | Source PDF layout | Chọn cách sắp xếp bố cục PDF nguồn. | Tùy chỉnh Xboss |
| Cắt lề trắng (PDF nguồn) | Trim white margins (source PDF) | Cắt bỏ lề trắng của trang PDF nguồn. | Tùy chỉnh Xboss |
| DPI xem trước nguồn | Source preview DPI | Thiết lập độ phân giải cho hình ảnh xem trước của PDF. | Tùy chỉnh Xboss |
| Source PDF: all pages | Source PDF: all pages | Chọn hiển thị tất cả trang hoặc một khoảng trang của PDF. | Tùy chỉnh Xboss |
| Source PDF from page | Source PDF from page | Chọn trang bắt đầu của PDF nguồn. | Tùy chỉnh Xboss |
| Source PDF through page | Source PDF through page | Chọn trang kết thúc của PDF nguồn. | Tùy chỉnh Xboss |
| Ẩn tóm tắt điều hành | Hide executive summary | Ẩn phần tóm tắt điều hành. | Tùy chỉnh Xboss |
| Ẩn biên bản trao đổi | Hide conversation transcript | Ẩn phần biên bản trao đổi. | Tùy chỉnh Xboss |
| Khoảng cách biên bản gọn | Compact transcript spacing | Giảm khoảng cách dòng trong biên bản trao đổi. | Tùy chỉnh Xboss |
| Xem trước | Preview | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Yêu cầu | Hệ thống điền | tự điền lúc tạo mới | Luôn bắt buộc | Không sửa tay |
| Thu phóng xem trước | Người dùng nhập | mặc định 100% | - | Luôn sửa được |
| Cỡ chữ thân (pt) | Người dùng nhập | mặc định 12.0 | - | Luôn sửa được |
| Hiện PDF nguồn trong xem trước | Người dùng nhập | mặc định True; tự điền lúc tạo mới | - | Luôn sửa được |
| Bố cục PDF nguồn | Người dùng nhập | mặc định Cổ điển (một ảnh mỗi trang PDF); tự điền lúc tạo mới | Luôn bắt buộc | Luôn sửa được |
| Cắt lề trắng (PDF nguồn) | Người dùng nhập | mặc định True | - | Luôn sửa được |
| DPI xem trước nguồn | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |
| Source PDF: all pages | Người dùng nhập | mặc định True; tự điền lúc tạo mới | - | Luôn sửa được |
| Source PDF from page | Người dùng nhập | mặc định 1; tự điền lúc tạo mới | - | Luôn sửa được |
| Source PDF through page | Người dùng nhập | mặc định 0; tự điền lúc tạo mới | - | Luôn sửa được |
| Ẩn tóm tắt điều hành | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Ẩn biên bản trao đổi | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Khoảng cách biên bản gọn | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Xem trước | Tự tính | tự tính từ Yêu cầu, Thu phóng xem trước, Cỡ chữ thân (pt), Cắt lề trắng (PDF nguồn) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Thu phóng xem trước:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| 100% | Xem trước bản in PDF với kích thước chuẩn. |
| 90% | Xem trước bản in PDF với kích thước thu nhỏ. |
| 80% | Xem trước bản bình tin PDF với kích thước thu nhỏ hơn. |

Giá trị của Bố cục PDF nguồn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cổ điển (một ảnh mỗi trang PDF) | - |
| Dải liền mạch | - |
| Dải liền mạch + luồng với tóm tắt | - |

## Giá trị tự động điền

Lúc tạo mới:
- Thu phóng xem trước: mặc định 100%
- Cỡ chữ thân (pt): mặc định 12.0
- Hiện PDF nguồn trong xem trước: mặc định True; tự điền lúc tạo mới
- Bố cục PDF nguồn: mặc định Cổ điển (một ảnh mỗi trang PDF); tự điền lúc tạo mới
- Cắt lề trắng (PDF nguồn): mặc định True
- DPI xem trước nguồn: mặc định 0.0
- Source PDF: all pages: mặc định True; tự điền lúc tạo mới
- Source PDF from page: mặc định 1; tự điền lúc tạo mới
- Source PDF through page: mặc định 0; tự điền lúc tạo mới
- Ẩn tóm tắt điều hành: mặc định False
- Ẩn biên bản trao đổi: mặc định False
- Khoảng cách biên bản gọn: mặc định False
- Yêu cầu: tự điền lúc tạo mới

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Download PDF Preview | luôn hiện | - | Tùy chỉnh Xboss | có |
| Print Summary PDF | luôn hiện | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Print Summary PDF trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy các tùy chọn từ cửa sổ wizard để thiết lập ngữ cảnh in.
  2. Hệ thống xác định báo cáo dựa trên định danh hành động báo cáo tổng hợp phê duyệt.
  3. Hệ thống chuẩn bị dữ liệu in bao gồm danh sách ID đang chọn, ID hiện tại và model yêu cầu phê duyệt.
  4. Hệ thống gửi yêu cầu tải xuống tệp PDF thông qua trình duyệt.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh chứng từ ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Download PDF Preview trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra yêu cầu tải xuống từ trình duyệt.
  2. Hệ thống lấy cấu hình từ cửa sổ tùy chọn in của trình thuật sĩ.
  3. Hệ thống xác định báo cáo dựa trên định danh `action_report_xb_approval_summary`.
  4. Hệ thống gộp ngữ cảnh hiện tại với các tùy chọn từ trình thuật sĩ bao gồm danh sách ID hoạt động, ID hoạt động và cấu hình in tóm tắt.
  5. Hệ thống thực thi lệnh tải xuống tệp PDF thông qua trình duyệt.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh báo cáo ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Source PDF: all pages, Source PDF from page, Source PDF through page | "Source PDF start page must be at least 1." | [?] |
| Lưu thay đổi Source PDF: all pages, Source PDF from page, Source PDF through page | "Source PDF end page cannot be before the start page." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Yêu cầu | Không sửa tay | Không thể chỉnh sửa trực tiếp |
| - | - | - |

Thêm và xóa chứng từ
Chứng từ được thêm khi ở trạng thái chưa xác định [?].
Chứng từ được xóa khi ở trạng thái chưa xác định [?].

Xóa chứng từ
Chứng từ được xóa ở trạng thái chưa xác định [?].

> **Lưu ý:** Khi thực hiện các thao tác liên quan đến phạm vi trang PDF nguồn, hệ thống hiển thị thông báo: "Source PDF start page must be at least 1." và "Source PDF end page cannot be before the start page."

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Hiện tại, mẫu dữ liệu không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Các quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc của nhóm chỉ cần thỏa mãn một trong số đó. Các trường, nút và menu sẽ bị ẩn dựa trên nhóm người dùng được gán.

Người dùng thuộc nhóm người dùng cơ bản có quyền đọc, ghi, tạo và xóa đối với mẫu in báo cáo phê duyệt. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-211 | Hệ thống sử dụng tham chiếu cứng đến báo cáo tổng hợp phê duyệt để hiển thị bản xem trước trong trình duyệt. | Việc sử dụng tham chiếu cứng có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình báo cáo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_approval_summary_print_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic xử lý hiển thị bản xem trước của trình duyệt (live preview) cho trình duyệt xem trước báo cáo. |
| HT-KT-212 | Hệ thống sử dụng tham chiếu cứng đến hành động báo cáo để thực hiện tải xuống PDF từ trình duyệt. | Việc sử dụng tham chiếu cứng có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình báo cáo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_approval_summary_print_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cố ý để đảm bảo trình duyệt tải xuống trực tiếp thay vì hiển thị trong iframe của web client. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/xb_approval_summary_print_wizard.md](../../_tech/ke_toan_tai_chinh/xb_approval_summary_print_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
