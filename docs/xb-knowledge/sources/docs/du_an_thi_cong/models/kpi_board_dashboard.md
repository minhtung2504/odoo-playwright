---
title: Số liệu đầu kỳ KPI
linh_vuc: Dự án & Thi công
loai: chung_tu
model: xb.cons.kpi.opening
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Số liệu đầu kỳ KPI

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Số liệu đầu kỳ KPI
- [Ai thao tác](#phân-quyền): Quản lý dự án và Quản lý KPI
- [Quy trình](#quy-trình): Nháp sang Đã xác nhận và ngược lại
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Confirm, Set to Draft, Lưu thay đổi, Tạo mới
- [Chặn chính](#quy-tắc-chặn): Lưu khi trùng lặp hoặc chọn tháng trong tương lai
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Số liệu đầu kỳ KPI: Làm thế nào để đưa chứng từ về trạng thái Nháp?
Cách hỏi khác: Cách đưa về bản thảo?; Làm sao để chỉnh sửa chứng từ đã xác nhận?
Nhấn nút Set to Draft trên chứng từ có trạng thái khác Đã xác nhận. Hệ thống sẽ cập nhật trạng thái của bản ghi thành Nháp.
Xem mục Set to Draft.

#### Số liệu đầu kỳ KPI: Tại sao không thể chỉnh sửa dữ liệu khi chứng từ ở trạng thái Đã xác nhận?
Cách hỏi khác: Tại sao hệ thống khóa chỉnh sửa?; Tại sao không sửa được dữ liệu?
Hệ thống khóa việc chỉnh sửa các trường dữ liệu khi trạng thái chuyển sang Đã xác nhận. Để thay đổi dữ liệu, người dùng phải chuyển trạng thái về Nháp trước.
Xem mục Sửa và xóa theo trạng thái.

#### Số liệu đầu kỳ KPI: Tại sao không thể lưu thay đổi khi chứng từ đã xác nhận?
Cách hỏi khác: Tại sao không lưu được?; Lỗi không cho sửa chứng từ đã xác nhận.
Hệ thống yêu cầu trạng thái phải là Nháp để lưu thay đổi. Nếu cố tình lưu khi ở trạng thái Đã xác nhận, hệ thống báo lỗi: "Confirmed opening entries cannot be modified. Set them back to draft first."
Xem mục Lưu thay đổi.

#### Số liệu đầu kỳ KPI: Tại sao không thể chọn tháng trong tương lai?
Cách hỏi khác: Tại sao không cho chọn tháng sau?; Lỗi chọn tháng trong tương lai.
Hệ thống yêu cầu chọn tháng hiện tại hoặc các tháng trước đó. Nếu chọn tháng trong tương lai, hệ thống báo lỗi: "The opening month %(month)s/%(year)s is in the future. Select %(cur_month)s/%(cur_year)s or an earlier month."
Xem mục Quy tắc chặn.

#### Số liệu đầu kỳ KPI: Làm thế nào để xóa chứng từ?
Cách hỏi khác: Cách xóa số liệu đầu kỳ?; Làm sao để xóa chứng từ?
Người dùng chỉ có thể xóa chứng từ khi trạng thái là Nháp.
Xem mục Sửa và xóa theo trạng thái.

#### Số liệu đầu kỳ KPI: các trường nào được phép chỉnh sửa khi ở trạng thái Nháp?
Cách hỏi khác: sửa được những trường nào khi ở trạng máy; chỉnh sửa dữ liệu bản thảo
Người dùng có thể thêm hoặc sửa các trường: Công ty, Dự án, Năm, Tháng, Doanh thu kế hoạch đầu kỳ, Doanh thu thực hiện đầu kỳ, Sản lượng kế hoạch đầu kỳ, Sản lượng thực hiện đầu kỳ, KH dòng thu đầu kỳ, TH dòng thu đầu kỳ, KH dòng chi đầu kỳ, TH dòng chi đầu kỳ, Lý do, TH chi phí đầu kỳ, KH chi phí đầu kỳ. Xem mục Sửa và xóa theo trạng thái.

#### Số liệu đầu kỳ KPI: trường Công ty và Trạng thái được tự động điền như thế nào?
Cách hỏi khác: công ty và trạng thái tự điền từ đâu; mặc định công ty và trạng thái
Trường Công ty mặc định tính lúc tạo mới. Trường Trạng thái mặc định là Nháp. Xem mục Giá trị tự động điền.

#### Số liệu đầu kỳ KPI: ai có quyền thực hiện các thao tác trên dữ liệu?
Cách hỏi khác: ai được quyền làm; phân quyền cho ai
Vai trò Quản trị viên bảng KPI có quyền thực hiện đầy đủ các thao tác trên dữ liệu. Vai trò Người dùng bảng KPI chỉ có quyền xem. Xem mục Phân quyền.

#### Số liệu đầu kỳ KPI: hệ thống có cho phép chọn tháng trong tương lai không?
Cách hỏi khác: chọn tháng tương lai có được không; chọn tháng sau này
Hệ thống không cho phép chọn tháng trong tương lai. Nếu người dùng chọn tháng trong tương lai, hệ thống yêu cầu chọn tháng hiện tại hoặc các tháng trước đó. Xem mục Sửa và xóa theo trạng thái.

#### Số liệu đầu kỳ KPI: ai có quyền nhấn nút Confirm và Set to Draft?
Cách hỏi khác: ai được bấm xác nhận; ai được đưa về bản thảo
Quản lý dự án và Quản lý KPI có quyền nhấn nút Confirm và Set to Draft. Xem mục Quy trình.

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

Các bước chính của chức năng:
1. Tạo mới Số liệu đầu kỳ KPI ở trạng thái Nháp.
2. Quản lý dự án hoặc Quản lý KPI nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
3. Hệ thống cho phép chuyển về trạng thái Nháp từ các trạng thái khác Đã xác nhận bằng nút Set to Draft.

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

Kết quả: Hệ thống lưu trữ số liệu đầu kỳ và chuyển trạng thái chứng từ.

### Xác nhận Số liệu đầu kỳ KPI
1. Truy cập menu Opening Entries.
2. Chọn chứng từ cần xác nhận.
3. Nhấn Confirm.

Kết quả: Chứng từ chuyển sang trạng thái Đã xác nhận.

### Đưa về bản thảo Số liệu đầu kỳ KPI
1. Truy cập menu Opening Entries.
2. Chọn chứng từ có trạng thái khác Đã xác nhận.
3. Nhấn Set to Draft.

Kết quả: Chứng từ trở về trạng thái bản thảo để chỉnh sửa.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản xác nhận Số liệu đầu kỳ KPI

1. Quản lý dự án tạo mới Số liệu đầu kỳ KPI với trạng thái Nháp.
2. Quản lý dự án nhập các thông tin cần thiết và nhấn nút Confirm.
3. Hệ thống kiểm tra quyền truy cập và lọc các bản ghi có trạng thái Nháp.
4. Hệ thống cập nhật trạng thái sang Đã xác nhận.
5. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.
6. Hệ thống không sinh chứng từ mới.

Số liệu minh họa:
- Trạng thái ban đầu: Nháp
- Trạng thái sau khi nhấn Confirm: Đã xác nhận
- Bút toán: Ghi nhận theo trường cấu hình.

### Kịch bản chuyển đổi trạng thái về Nháp

1. Quản lý dự án chọn bản ghi Số liệu đầu kỳ KPI đang ở trạng thái Đã xác nhận.
2. Quản lý dự án nhấn nút Set to Draft.
3. Hệ thống kiểm tra quyền truy cập của người dùng.
4. Hệ thống lọc các bản ghi có trạng thái Đã xác nhận.
5. Hệ thống cập nhật trạng thái của các bản ghi này thành Nháp.
6. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.
7. Hệ thống không sinh chứng từ mới.

Số liệu minh họa:
- Trạng thái ban đầu: Đã xác nhận
- Trạng thái sau khi nhấn Set to Draft: Nháp
- Bút toán: Ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống không cho phép chỉnh sửa dữ liệu khi trạng thái là **Đã xác nhận**. Nếu cố tình thay đổi, hệ thống sẽ báo lỗi: "Confirmed opening entries cannot be modified. Set them back to draft first."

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
| Doanh thu kế hoạch đầu kỳ | Opening Plan Revenue | Doanh thu kế hoạch đầu kỳ. | Tùy chỉnh Xboss |
| Doanh thu thực hiện đầu kỳ | Opening Actual Revenue | Doanh thu thực hiện đầu kỳ. | Tùy chỉnh Xboss |
| Sản lượng kế hoạch đầu kỳ | Opening Plan Production | Sản lượng kế hoạch đầu kỳ. | Tùy chỉnh Xboss |
| Sản lượng thực hiện đầu kỳ | Opening Actual Production | Sản lượng thực hiện đầu kỳ. | Tùy chỉnh Xboss |
| KH dòng thu đầu kỳ | Opening Plan Cash In | Kế hoạch dòng thu đầu kỳ. | Tùy chỉnh Xboss |
| TH dòng thu đầu kỳ | Opening Actual Cash In | Thực hiện dòng thu đầu kỳ. | Tùy chỉnh Xboss |
| KH dòng chi đầu kỳ | Opening Plan Cash Out | Kế hoạch dòng chi đầu kỳ. | Tùy chỉnh Xboss |
| TH dòng chi đầu kỳ | Opening Actual Cash Out | Thực hiện dòng chi đầu kỳ. | Tùy chỉnh Xboss |
| Lý do | Reason | Ghi chú lý do. | Tùy chỉnh Xboss |
| Trạng thái | State | Chọn trạng thái bản ghi. | Tùy chỉnh Xboss |
| BLĐ phụ trách | Responsible Management | Chọn lãnh đạo phụ trách. | Tùy chỉnh Xboss |
| GĐDA/CHT | Project Manager | Chọn Giám đốc dự án/Chủ trì. | Tùy chỉnh Xboss |
| TH chi phí đầu kỳ | Opening Actual Cost | Chi phí thực hiện đầu kỳ. | Tùy chỉnh Xboss |
| KH chi phí đầu kỳ | Opening Plan Cost | Chi phí kế hoạch đầu kỳ. | Tùy chỉnh Xboss |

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
- Kết quả: trạng thái đổi thành Nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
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
- Dữ liệu tự lấy: -
- Kết quả: -
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: Nhóm quyền Project Managers và KPI Board Managers. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái là Đã xác nhận. Thiếu thì hệ thống báo "Only Project Managers and KPI Board Managers can confirm opening entries or set them back to draft."
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền truy cập trạng thái của người dùng [Code]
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

Người dùng có thể thêm hoặc sửa dữ liệu khi chứng từ ở trạng thái Nháp.

Hệ thống khóa việc chỉnh sửa các trường dữ liệu khi trạng thái chuyển sang Đã xác nhận. Để thay đổi dữ liệu sau khi đã xác nhận, người dùng phải chuyển trạng thái về Nháp.

Người dùng chỉ có thể xóa chứng từ khi trạng thái là Nháp.

> **Lưu ý:** Hệ thống kiểm tra tháng của dữ liệu đầu kỳ. Nếu người dùng chọn tháng trong tương lai, hệ thống yêu cầu chọn tháng hiện tại hoặc các tháng trước đó.

> **Quan trọng:** Việc xóa chứng từ ở trạng thái **Đã xác nhận** chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng bảng KPI có quyền xem dữ liệu, trong khi Quản trị viên bảng KPI có quyền đọc, ghi, tạo và xóa.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Hệ thống kiểm tra quyền dựa trên sự kết hợp giữa quyền mẫu dữ liệu và quy tắc lọc toàn cục; cả hai điều kiện phải thỏa mãn đồng thời. Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, dữ liệu được tách biệt giữa các đơn vị.

Các nút Xác nhận, Đặt lại thành bản thảo và các menu liên quan bị ẩn đối với nhóm Người dùng bảng KPI. Một số chức năng được thực thi vượt phân quyền như Xác nhận, Đặt lại thành bản thảo, Lấy dữ liệu trước kỳ và Xác nhận trước kỳ.

Vai trò Quản trị viên bảng KPI có quyền thực hiện đầy đủ các thao tác trên dữ liệu. Vai trò Người dùng bảng KPI chỉ có quyền xem và chưa xác định [?] các quyền thực thi khác.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-002 | Hệ thống cho phép Quản lý dự án chỉ đọc được các bản ghi đã xác nhận, nhưng vẫn cho phép họ thực hiện hành động xác nhận cho các bản ghi ở trạng thái Dự thảo. | Việc thay đổi trạng thái từ Dự thảo sang Xác nhận được thực hiện với quyền hệ thống để đảm bảo quy trình nghiệp vụ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế chủ đích để xử lý quy trình nghiệp vụ. |
| HT-DA-003 | Hệ thống cho phép quyền hệ thống để thực hiện việc chuyển đổi trạng thái từ Xác nhận sang Bản thảo. | Việc sử dụng quyền hệ thống tại đây là cần thiết để vượt qua các ràng buộc kiểm tra quyền truy cập trong quá trình thay đổi trạng thái. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |
| HT-DA-004 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu KPI mở đầu, lấy dữ liệu từ các dự án thuộc công ty. | Việc sử dụng quyền hệ thống đảm bảo tính toàn vẹn của dữ liệu khi truy vấn, nhưng có thể gây rủi ro nếu các quyền truy cập của người dùng bị bỏ qua. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | Gianh_nguyen_vi_day_la_chuc_nang_truy_van_du_lieu_tong_hop. |
| HT-DA-005 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu các mục nhập đã được xác nhận trước một thời điểm cụ thể, loại bỏ các mục nhập ở trạng thái Dự thảo. | Dữ liệu hiển thị trên bảng điều khiển phản ánh đúng thực tế vì không bị hạn chế bởi quyền truy cập dữ liệu của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | Giệc nguyên vì hành vi này được thiết kế để dữ liệu hiển thị trên bảng điều khiển phản ánh đúng thực tế. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/xb_cons_kpi_opening.md](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
