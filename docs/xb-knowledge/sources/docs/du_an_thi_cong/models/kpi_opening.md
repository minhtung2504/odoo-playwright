---
title: Số liệu đầu kỳ KPI
linh_vuc: Dự án & Thi công
loai: chung_tu
model: xb.cons.kpi.opening
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Số liệu đầu kỳ KPI

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Số liệu đầu kỳ KPI
- [Ai thao tác](#phân-quyền): Quản lý dự án và Quản lý bảng KPI
- [Quy trình](#quy-trình): Nháp sang Đã xác nhận và ngược lại
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Set to Draft và Lưu thay đổi
- [Chặn chính](#quy-tắc-chặn): Lưu khi trạng thái Đã xác nhận hoặc chọn tháng trong tương lai
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Số liệu đầu kỳ KPI: Làm thế nào để đưa chứng từ về bản nháp?
Cách hỏi khác: Cách chuyển trạng thái về Nháp?; Làm sao để sửa dữ liệu đã xác nhận?
Người dùng chọn chứng từ có trạng thái khác Đã xác nhận và nhấn nút Set to Draft. Hệ thống sẽ cập nhật trạng thái của bản ghi về Nháp. Xem mục Đưa về bản nháp Số liệu đầu kỳ KPI.

#### Số liệu đầu kỳ KPI: Tại sao không thể chỉnh sửa dữ liệu khi trạng thái là Đã xác nhận?
Cách hỏi khác: Tại sao hệ thống khóa các trường khi đã xác nhận?; Lỗi không cho sửa dữ liệu khi đã xác nhận.
Hệ thống khóa toàn bộ các trường khi trạng thái là Đã xác nhận để đảm bảo tính toàn vẹn của dữ liệu. Để chỉnh sửa, người dùng phải chuyển trạng thái về Nháp trước. Xem mục Sửa và xóa theo trạng thái.

#### Số liệu đầu kỳ KPI: Tại sao hệ thống báo lỗi khi chọn tháng trong tương lai?
Cách hỏi khác: Tại sao không cho chọn tháng sau?; Lỗi chọn tháng không hợp lệ.
Hệ thống kiểm tra tháng của Số liệu đầu kỳ KPI và yêu cầu chọn tháng hiện tại hoặc các tháng trước đó. Hệ thống báo lỗi nếu người dùng chọn tháng trong tương lai. Xem mục Sửa và xóa theo trạng thái.

#### Số liệu đầu kỳ KPI: Hệ thống báo lỗi gì khi lưu thay đổi nếu chưa chuyển về bản nháp?
Cách hỏi khác: Lỗi khi sửa chứng từ đã xác nhận; Tại sao không lưu được?
Hệ thống báo "Confirmed opening entries cannot be modified. Set them back to draft first." khi người dùng cố gắng thay đổi dữ liệu trên chứng từ có trạng thái Đã xác nhận. Xem mục Lưu thay đổi.

#### Số liệu đầu kỳ KPI: Làm thế nào để tạo mới chứng từ?
Cách hỏi khác: Cách tạo mới số liệu đầu kỳ?; Các bước tạo mới.
Người dùng chọn tạo mới, nhập các thông tin bắt buộc gồm Công ty, Dự án, Năm, Tháng, Trạng thái và nhấn Confirm. Hệ thống tạo mới chứng từ với các thông tin đã nhập. Xem mục Tạo mới Số liệu đầu kỳ KPI.

#### Kiểm tra tháng của Số liệu đầu kỳ KPI
Cách hỏi khác: Tại sao không cho chọn tháng trong tương lai; Quy định về chọn tháng là gì
Hệ thống yêu cầu chọn tháng hiện tại hoặc các tháng trước đó. Hệ thống sẽ báo lỗi nếu người dùng chọn tháng trong tương lai. Xem mục Sửa và xóa theo trạng thái.

#### Số liệu đầu kỳ KPI: Quyền hạn của Người dùng bảng KPI
Cách hỏi khác: Ai có quyền xem dữ liệu; Vai trò của Người dùng bảng KPI là gì
Người dùng thuộc nhóm Người dùng bảng KPI có quyền xem dữ liệu. Hệ thống áp dụng quy tắc lọc bản ghi để người dùng chỉ thấy dữ liệu của công ty đang chọn. Xem mục Phân quyền.

#### Số liệu đầu kỳ KPI: Quyền hạn của Quản trị viên bảng KPI
Cách hỏi khác: Ai có quyền chỉnh sửa và quản trị; Vai trò của Quản trị viên bảng KPI là gì
Người dùng thuộc nhóm Quản trị viên bảng KPI có quyền đọc, ghi, tạo và xóa. Nhóm này có quyền thực hiện các thao tác chỉnh sửa và quản trị. Xem mục Phân quyền.

#### Số liệu đầu kỳ KPI: Tự động điền thông tin khi tạo mới
Cách hỏi khác: Trường nào tự động điền khi tạo mới; Công ty và Trạng thái lấy từ đâu
Trường Công ty mặc định tính lúc tạo mới và trường Trạng thái mặc định là Nháp. Xem mục Giá trị tự động điền.

#### Số liệu đầu kỳ KPI: Ràng buộc dữ liệu trùng lặp
Cách hỏi khác: Làm thế nào nếu dữ liệu đã tồn tại; Hệ thống báo gì khi trùng dữ liệu
Hệ thống báo lỗi "Opening entry already exists for this project/year/month" nếu dữ liệu đã tồn tại cho dự án, năm và tháng đó. Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Jobs ‣ KPI Boards ‣ Opening Entries.

Các danh mục cần khai báo trước:
*   Công ty
*   Dự án
*   Tiền tệ
*   BLĐ phụ trách
*   GĐDA/CHT

Các trường bắt buộc nhập khi tạo chứng từ:
*   Công ty
*   Dự án
*   Năm
*   Tháng
*   Trạng thái

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã xác nhận

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã xác nhận | Confirm | Quản lý dự án, Quản lý KPI | Luôn |
| Trạng thái khác Đã xác nhận | Nháp | Set to Draft | Quản lý dự án, Quản lý KPI | - |

> **Lưu ý:** Các trường dữ liệu thay đổi khi nhấn nút chưa được xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Số liệu đầu kỳ KPI
1. Truy cập menu Opening Entries.
2. Chọn tạo mới chứng từ.
3. Nhập các thông tin bắt buộc:
   - Công ty
   - Dự án
   - Năm
   - Tháng
   - Trạng thái
4. Nhấn Confirm để xác nhận.

Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

### Xác nhận Số liệu đầu kỳ KPI
1. Truy cập menu Opening Entries.
2. Chọn chứng từ cần xác nhận.
3. Nhấn Confirm.

Kết quả: Trạng thái chứng từ chuyển sang Đã xác nhận.

### Đưa về bản nháp Số liệu đầu kỳ KPI
1. Truy cập menu Opening Entries.
2. Chọn chứng từ có trạng thái khác Đã xác nhận.
3. Nhấn Set to Draft.

Kết quả: Trạng thái chứng từ chuyển về bản nháp.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản xác nhận Số liệu đầu kỳ KPI

1. Người dùng tạo bản ghi Số liệu đầu kỳ KPI với trạng thái Nháp.
2. Người dùng nhập các thông tin cần thiết và nhấn nút Confirm.
3. Hệ thống kiểm tra quyền truy cập và lọc các bản ghi có trạng thái Nháp.
4. Hệ thống cập nhật trạng thái bản ghi sang Đã xác nhận.
5. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.
6. Hệ thống không sinh chứng từ mới.

> **Lưu ý:** Các trường dữ liệu thay đổi khi nhấn nút chưa được xác định [?].

### Kịch bản đưa bản ghi về trạng thái Nháp

1. Bản ghi Số liệu đầu kỳ KPI đang ở trạng thái Đã xác nhận.
2. Người dùng nhấn nút Set to Draft.
3. Hệ thống kiểm tra quyền truy cập của người dùng.
4. Hệ thống lọc các bản ghi có trạng thái Đã xác nhận.
5. Hệ thống cập nhật trạng thái bản ghi thành Nháp.
6. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.
7. Hệ thống không sinh chứng từ mới.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (19 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Công ty | Company Id | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Dự án | Project | Chọn dự án liên quan. | Tùy chỉnh Xboss |
| Năm | Year | Chọn năm báo cáo. | Tùy chỉnh Xboss |
| Tháng | Month | Chọn tháng báo cáo. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Doanh thu kế hoạch đầu kỳ | Opening Plan Revenue | Ghi nhận doanh thu kế hoạch đầu kỳ. | Tùy chỉnh Xboss |
| Doanh thu thực hiện đầu kỳ | Opening Actual Revenue | Ghi nhận doanh thu thực hiện đầu kỳ. | Tùy chỉnh Xboss |
| Sản lượng kế hoạch đầu kỳ | Opening Plan Production | Ghi nhận sản lượng kế hoạch đầu kỳ. | Tùy chỉnh Xboss |
| Sản lượng thực hiện đầu kỳ | Opening Actual Production | Ghi nhận sản lượng thực hiện đầu kỳ. | Tùy chỉnh Xboss |
| KH dòng thu đầu kỳ | Opening Plan Cash In | Ghi nhận kế hoạch dòng thu đầu kỳ. | Tùy chỉnh Xboss |
| TH dòng thu đầu kỳ | Opening Actual Cash In | Ghi nhận thực hiện dòng thu đầu kỳ. | Tùy chỉnh Xboss |
| KH dòng chi đầu kỳ | Opening Plan Cash Out | Ghi nhận kế hoạch dòng chi đầu kỳ. | Tùy chỉnh Xboss |
| TH dòng chi đầu kỳ | Opening Actual Cash Out | Ghi nhận thực hiện dòng chi đầu kỳ. | Tùy chỉnh Xboss |
| Lý do | Reason | Ghi chú nội dung. | Tùy chỉnh Xboss |
| Trạng thái | State | Chọn trạng thái bản ghi. | Tùy chỉnh Xboss |
| BLĐ phụ trách | Responsible Management | Chọn lãnh đạo phụ trách. | Tùy chỉnh Xboss |
| GĐDA/CHT | Project Manager | Chọn giám đốc dự án. | Tùy chỉnh Xboss |
| TH chi phí đầu kỳ | Opening Actual Cost | Ghi nhận chi phí thực hiện đầu kỳ. | Tùy chỉnh Xboss |
| KH chi phí đầu kỳ | Opening Plan Cost | Ghi nhận chi phí kế hoạch đầu kỳ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái là Đã xác nhận |
| Dự án | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái là Đã xác nhận |
| Năm | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái là Đã xác nhận |
| Tháng | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái là Đã xác nhận |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Doanh thu kế hoạch đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| Doanh thu thực hiện đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| Sản lượng kế hoạch đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| Sản lượng thực hiện đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| KH dòng thu đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| TH dòng thu đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| KH dòng chi đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| TH dòng chi đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| Lý do | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| Trạng thái | Người dùng nhập | mặc định Nháp | Luôn bắt buộc | Luôn sửa được |
| BLĐ phụ trách | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| GĐDA/CHT | Tự lấy | lấy từ Dự án | - | Luôn sửa được |
| TH chi phí đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |
| KH chi phí đầu kỳ | Người dùng nhập | - | - | Khóa khi Trạng thái là Đã xác nhận |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ chưa được phê duyệt |
| Đã xác nhận | Chứng từ đã được phê duyệt |

## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Nháp

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | luôn hiện | project manager, KPI Board / Manager | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Trạng thái khác Đã xác nhận | project manager, KPI Board / Manager | Tùy chỉnh Xboss | có |

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Số liệu đầu kỳ KPI
- Ai được chạy: project manager, KPI Board / Manager. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái khác Đã xác nhận.
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền truy cập của người dùng.
  2. Hệ thống lọc các bản ghi có trạng thái Đã xác nhận.
  3. Hệ thống cập nhật trạng thái của các bản ghi này thành Nháp.
- Dữ liệu tự lấy: -
- Kết quả: trạng thái đổi thành Nháp; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Số liệu đầu kỳ KPI
- Ai được chạy: project manager, KPI Board / Manager. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: trạng thái Nháp.
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền truy cập của người dùng.
  2. Hệ thống lọc các bản ghi có trạng thái Nháp.
  3. Hệ thống cập nhật trạng thái các bản ghi này sang Đã xác nhận.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã xác nhận; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: Nhóm quyền Quản lý dự án và Quản lý bảng KPI. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái Nháp. Thiếu thì hệ thống báo "Confirmed opening entries cannot be modified. Set them back to draft first."
- Các bước xử lý:
  1. Kiểm tra quyền truy cập của người dùng hiện tại [Code]
  2. Kiểm tra điều kiện thay đổi dữ liệu khi trạng thái là Đã xác nhận [Code]
  3. Thực thi lưu thay đổi của hệ thống
- Dữ liệu tự lấy: -
- Kết quả: -
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: Nhóm quyền Project Managers và KPI Board Managers. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái là Đã xác nhận. Thiếu thì hệ thống báo "Only Project Managers and KPI Board Managers can confirm opening entries or set them back to draft."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền truy cập trạng thái [Code]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh chứng từ ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "Confirmed opening entries cannot be deleted. Set them back to draft first." | [?] |
| Lưu thay đổi Năm, Tháng | "The opening month %(month)s/%(year)s is in the future. Select %(cur_month)s/%(cur_year)s or an earlier month." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Opening entry already exists for this project/year/month" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The month of an opening entry must be between 1 and 12." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Công ty | Nháp | Cho phép |
| Dự án | Nháp | Cho phép |
| Năm | Nháp | Cho phép |
| Tháng | Nháp | Cho phép |
| Doanh thu kế hoạch đầu kỳ | Nháp | Cho phép |
| Doanh thu thực hiện đầu kỳ | Nháp | Cho phép |
| Sản lượng kế hoạch đầu kỳ | Nháp | Cho phép |
| Sản lượng thực hiện đầu kỳ | Nháp | Cho phép |
| KH dòng thu đầu kỳ | Nháp | Cho phép |
| TH dòng thu đầu kỳ | Nháp | Cho phép |
| KH dòng chi đầu kỳ | Nháp | Cho phép |
| TH dòng chi đầu kỳ | Nháp | Cho phép |
| Lý do | Nháp | Cho phép |
| TH chi phí đầu kỳ | Nháp | Cho phép |
| KH chi phí đầu kỳ | Nháp | Cho phép |
| Tất cả các trường trên | Đã xác nhận | Khóa |

Chi tiết điều kiện:
*   Thêm mới: Cho phép thêm mới khi trạng thái là Nháp.
*   Chỉnh sửa: Cho phép chỉnh sửa khi trạng thái là Nháp. Hệ thống khóa toàn bộ các trường khi trạng thái là Đã xác nhận. Để chỉnh sửa, người dùng phải chuyển trạng thái về Nháp trước.
*   Xóa: Chưa xác định [?].

> **Lưu ý:** Hệ thống kiểm tra tháng của Số liệu đầu kỳ KPI. Nếu chọn tháng trong tương lai, hệ thống yêu cầu chọn tháng hiện tại hoặc các tháng trước đó.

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
| kpi board user | có | - | - | - |
| kpi board manager | có | có | có | có |

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng bảng KPI có quyền xem dữ liệu, trong khi nhóm Quản trị viên bảng KPI có quyền đọc, ghi, tạo và xóa.

Quy tắc lọc bản ghi áp dụng cho mọi người thuộc nhóm Người dùng bảng KPI và Quản trị viên bảng KPI chỉ thấy dữ liệu của công ty đang chọn. Hệ thống kiểm tra quyền truy cập bằng cách gộp quyền trên mô hình và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một.

Mô hình có trường Công ty và áp dụng quy tắc lọc theo công ty. Các nút Xác nhận, Đặt lại là Bản thảo và menu liên quan bị ẩn hoặc hiển thị tùy theo nhóm người dùng. Một số chức năng thực hiện vượt phân quyền để đảm bảo nghiệp vụ.

Vai trò Người dùng bảng KPI có quyền xem dữ liệu [Code]. Vai trò Quản trị viên bảng KPI có quyền thực hiện các thao tác chỉnh sửa và quản trị [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-002 | Hệ thống cho phép Quản lý dự án chỉ đọc cấu hình dữ liệu mở đầu, nhưng vẫn cho phép thay đổi trạng thái của bản ghi đến trạng thái Xác nhận sau khi kiểm tra quyền truy cập. | Việc thay đổi trạng thái này diễn ra dưới quyền hệ thống để đảm bảo quy trình nghiệp vụ được thực hiện đúng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-DA-003 | Hệ thống sử dụng quyền hệ thống để cập nhật trạng thái đơn hàng từ xác nhận sang bản thảo. | Việc sử dụng quyền hệ thống là cần thiết để ghi đè trạng thái của các bản ghi đã xác nhận, vì hành vi chuẩn của Odoo là chặn quyền ghi trên các bản ghi đã xác nhận. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn của Odoo để đáp ứng yêu cầu nghiệp vụ. |
| HT-DA-004 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu KPI mở đầu, đảm bảo lấy được đầy đủ dữ liệu từ các dự án thuộc công ty. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cần thiết để đảm bảo tính toàn vẹn của dữ liệu khi truy vấn. |
| HT-DA-005 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu các mục nhập đã được xác nhận trước một thời điểm cụ thể, đảm bảo các mục nhập này không bị bỏ qua trong quá trình hiển thị trên bảng điều khiển. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/xb_cons_kpi_opening.md](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
