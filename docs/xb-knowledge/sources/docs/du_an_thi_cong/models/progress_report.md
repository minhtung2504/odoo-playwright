---
title: Báo Cáo Sản Lượng
linh_vuc: Dự án & Thi công
loai: chung_tu
model: project.progress.report
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Báo Cáo Sản Lượng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Báo Cáo Sản Lượng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp, Đã gửi, Đã duyệt, Đã từ chối
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Submit, Approve, Reject, Draft, Nhân bản
- [Chặn chính](#quy-tắc-chặn): Ngày bắt đầu báo cáo phải trước Ngày kết thiết báo cáo
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Báo Cáo Sản Lượng: Làm thế nào để phê duyệt báo cáo?
Cách hỏi khác: Cách duyệt báo cáo; Phê duyệt báo cáo
Nhấn nút **Approve** trên báo cáo sản lượng. Hệ thống cập nhật trạng thái thành **Đã duyệt** và thực hiện các hành động bổ sung cho các sản phẩm bàn giao. Xem mục Xác nhận.

#### Báo Cáo Sản Lượng: Làm thế nào để chuyển báo cáo về trạng thái Nháp?
Cách hỏi khác: Cách đưa về bản nháp; Chuyển về Nháp
Nhấn nút **Draft** trên báo cáo sản lượng có trạng thái khác **Đã từ chối**. Hệ thống thiết lập trạng thái thành **Nháp** và thực hiện hành động thiết lập lại cho các sản phẩm bàn giao. Xem mục Chuyển về Nháp.

#### Báo Cáo Sản Lượng: Làm thế nào để từ chối báo cáo?
Cách hỏi khác: Cách từ chối báo cáo; Từ chối báo cáo
Nhấn nút **Reject** trên báo cáo sản lượng. Hệ thống cập nhật trạng thái thành **Đã từ chối** và thực hiện hành động từ chối tùy chỉnh cho các sản phẩm bàn giao. Xem mục Từ chối.

#### Báo Cáo Sản Lượng: Tại sao không thể xóa báo cáo?
Cách hỏi khác: Tại sao không xóa được; Lỗi không xóa được báo cáo
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Các trường.

#### Báo Cáo Sản Lượng: Tại sao hệ thống báo lỗi khi lưu ngày bắt đầu và ngày kết thúc báo cáo?
Cách hỏi khác: Lỗi ngày bắt đầu và ngày kết thúc; Week start date must be before week end date
Hệ thống báo lỗi "Week start date must be before week end date." khi lưu thay đổi **Ngày bắt đầu báo cáo** và **Ngày kết thúc báo cáo**. Xem mục Quy tắc chặn.

#### Báo Cáo Sản Lượng: Có thể chỉnh sửa báo cáo khi nào?
Cách hỏi khác: Khi nào được sửa báo cáo; Cho phép sửa báo cáo
Người dùng có thể thêm hoặc sửa báo cáo khi trạng thái là **Nháp** hoặc **Đã gửi**. Các trường như **Tên báo cáo**, **Gói thầu**, **Loại**, **Hợp đồng bán hàng**, **Hợp đồng nhà thầu phụ**, **Ngày bắt đầu báo cáo**, **Ngày kết thúc báo cáo**, **Các báo cáo sản lượng khác**, **Tổng giá trị thực hiện đợt này**, **Tổng giá trị Lũy kế kỳ trước**, **Tổng giá trị Lũy kế đến hiện tại**, **Tổng giá trị còn lại** và **Ghi chú** đều được cho phép chỉnh sửa trong hai trạng thái này. Xem mục Sửa và xóa theo trạng thái.

#### Báo Cáo Sản Lượng: Có thể xóa báo cáo không?
**Cách hỏi khác:** Xóa báo cáo; Cho phép xóa báo cáo không
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Báo Cáo Sản Lượng: Ai có quyền thực hiện báo cáo?
**Cách hỏi khác:** Phân quyền báo cáo; Ai được làm báo cáo
Người dùng thuộc nhóm Người dùng dự án có quyền đọc, ghi, tạo và xóa báo cáo tiến độ dự án. Người dùng thuộc nhóm Cổng thông tin có quyền đọc, ghi và tạo báo cáo.
Xem mục Phân quyền.

#### Báo Cáo Sản Lượng: Các trường nào tự động điền khi chọn hoặc đổi trường?
**Cách hỏi khác:** Tự động điền trường nào; Khi đổi hợp đồng thì trường nào tự điền
Khi đổi Hợp đồng bán hàng, Hợp đồng nhà thầu phụ, Ngày bắt đầu báo cáo, Ngày kết thúc báo cáo: hệ thống điền Các báo cáo sản lượng khác.
Xem mục Giá trị tự động điền.

#### Báo Cáo Sản Lượng: Các trường nào tự động điền khi lưu?
**Cách hỏi khác:** Lưu báo cáo tự điền gì; Các trường tự động điền khi lưu
Khi lưu, hệ thống tự điền các trường: Dự án, Tiền tệ, Company, Tổng giá trị thực hiện đợt này.
Xem mục Giá trị tự động điền.

#### Báo Cáo Sản Lượng: Nút Submit có tác dụng gì?
**Cách hỏi khác:** Nút Submit làm gì; Cách gửi báo cáo
Nút Submit cập nhật Trạng thái thành Đã gửi và thực hiện hành động gửi sản phẩm tùy chỉnh.
Xem mục Submit.

#### Báo Cáo Sản Lượng: Nút Reject có tác dụng gì?
**Cách hỏi khác:** Nút Reject làm gì; Cách từ chối báo cáo
Nút Reject cập nhật Trạng thái thành Đã từ chối và thực hiện hành động từ chối tùy chỉnh cho các sản phẩm bàn giao. Nút này chỉ khả dụng khi trạng thái hiện tại là Đã từ chối.
Xem mục Reject.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu để mở chứng từ: không có.

Danh mục cần khai báo trước:
*   Gói thầu
*   Dự án
*   Hợp đồng bán hàng
*   Hợp đồng nhà thầu phụ
*   Tiền tệ
*   Company
*   Nhà Thầu
*   Progress Report Approver

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã gửi -> Đã duyệt / Đã từ chối

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã gửi | Submit | - | - |
| Đã gửi | Đã duyệt | Approve | - | - |
| Đã từ chối | Nháp | Draft | - | - |
| Đã từ chối | Đã từ chối | Reject | - | Trạng thái là Đã từ chối |

> **Lưu ý:** Nút Reject chỉ khả dụng khi trạng thái hiện tại là Đã từ chối.

## Hướng dẫn thao tác

1. Chọn Báo Cáo Sản Lượng từ danh sách chứng từ.
2. Nhấn nút Tạo mới.
3. Nhập thông tin vào các trường bắt buộc.
4. Nhấn Lưu để lưu bản ghi với trạng thái Nháp.

### Xác nhận
1. Mở báo cáo sản lượng cần phê duyệt.
2. Nhấn nút Approve.
3. Hệ thống cập nhật trạng thái chứng từ.

### Từ chối
1. Mở báo cáo sản lượng cần từ chối.
2. Nhấn nút Reject.
3. Hệ thống cập nhật trạng thái chứng từ thành Đã từ chối.

### Chuyển về Nháp
1. Mở báo cáo sản lượng có trạng thái khác Đã từ chối.
2. Nhấn nút Draft.
3. Hệ thống cập nhật trạng thái chứng từ về Nháp.

### Gửi báo cáo
1. Mở báo cáo sản lượng có trạng thái khác Đã gửi.
2. Nhấn nút Submit.
3. Hệ thống cập nhật trạng thái chứng từ.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản gửi báo cáo sản lượng

1. Người dùng tạo Báo Cáo Sản Lượng với trạng thái Nháp.
2. Người dùng nhấn nút Submit để chuyển trạng thái sang Đã gửi.
3. Hệ thống cập nhật Trạng thái thành Đã gửi.
4. Hệ thống thực hiện hành động gửi sản phẩm tùy chỉnh.
5. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Sản lượng: 100 (số liệu minh họa)
- Trạng thái sau khi Submit: Đã gửi

### Kịch bản từ chối báo cáo sản lượng

1. Người dùng tạo Báo Cáo Sản Lượng với trạng thái Đã từ chối.
2. Người dùng nhấn nút Reject.
3. Hệ thống cập nhật Trạng thái thành Đã từ chối.
4. Hệ thống thực hiện hành động từ chối tùy chỉnh cho các sản phẩm bàn giao.
5. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Nút Reject chỉ khả dụng khi trạng thái hiện tại là Đã từ chối.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (21 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên báo cáo | Name | Tên báo cáo | Tùy chỉnh Xboss |
| Gói thầu | Job Order/Subcontractor Job | Liên kết với gói thầu cụ thể. | Tùy chỉnh Xboss |
| Dự án | Project | Liên kết với dự án quản lý. | Tùy chỉnh Xboss |
| Loại | Type | Chọn loại báo cáo tiến độ. | Tùy chỉnh Xboss |
| Hợp đồng bán hàng | Sales Contract | Liên kết với hợp đồng bán hàng. | Tùy chỉnh Xboss |
| Là Lệnh giao việc Thầu phụ | Is Subcontractor Job Order | Xác định nếu là lệnh giao việc cho thầu phụ. | Tùy chỉnh Xboss |
| Hợp đồng nhà thầu phụ | Subcontractor's Contract | Liên kết với hợp đồng nhà thầu phụ. | Tùy chỉnh Xboss |
| Ngày bắt đầu báo cáo | Week Start Date | Ngày bắt đầu của kỳ báo cáo. | Tùy chỉnh Xboss |
| Ngày kết thúc báo cáo | Week End Date | Ngày kết thúc của kỳ báo cáo. | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái hiện tại của báo cáo. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Đơn vị tiền tệ sử dụng. | Tùy chỉnh Xboss |
| Company | Company | Công ty quản lý báo cáo. | Tùy chỉnh Xboss |
| Gói thầu | Contract Ref No | Số tham chiếu của gói thầu. | Tùy chỉnh Xboss |
| Các báo cáo sản lượng khác | Task Deliverables | Danh sách các báo cáo sản lượng khác. | Tùy chỉnh Xboss |
| Tổng giá trị thực hiện đợt này | Total Executed Value | Giá trị thực hiện trong đợt này. | Tùy chỉnh Xboss |
| Tổng giá trị Lũy kế kỳ trước | Total Previous Cumulative Amount | Tổng giá trị lũy kế từ các kỳ trước. | Tùy chỉnh Xboss |
| Tổng giá trị Lũy kế đến hiện tại | Total Current Cumulative Amount | Tổng giá trị lũy kế đến hiện tại. | Tùy chỉnh Xboss |
| Tổng giá trị còn lại | Total Remaining Amount | Giá trị còn lại cần thực hiện. | Tùy chỉnh Xboss |
| Ghi chú | Note | Ghi chú bổ sung cho báo cáo. | Tùy chỉnh Xboss |
| Nhà Thầu | Customer/Vendor | Nhà thầu thực hiện công việc. | Tùy chỉnh Xboss |
| Progress Report Approver | Progress Report Approver | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên báo cáo | Người dùng nhập | mặc định get_default_name | - | Khóa khi luôn khóa trên một số màn hình |
| Gói thầu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Dự án | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Loại | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi luôn khóa trên một số màn hình |
| Hợp đồng bán hàng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Là Lệnh giao việc Thầu phụ | Tự lấy | lấy từ Gói thầu | - | Luôn sửa được |
| Hợp đồng nhà thầu phụ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Ngày bắt đầu báo cáo | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc [Đã duyệt, Đã từ chối] |
| Ngày kết thúc báo cáo | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc [Đã duyệt, Đã từ chối] |
| Trạng thái | Người dùng nhập | mặc định Nháp | - | Luôn sửa được |
| Tiền tệ | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Company | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Gói thầu | Tự lấy | lấy từ Hợp đồng nhà thầu phụ | - | Luôn sửa được |
| Các báo cáo sản lượng khác | Người dùng nhập | điền khi đổi Hợp đồng bán hàng, Hợp đồng nhà thầu phụ, Ngày bắt đầu báo cáo | - | Khóa khi Trạng thái thuộc [Đã duyệt, Đã từ chối] |
| Tổng giá trị thực hiện đợt này | Tự tính | tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tổng giá trị Lũy kế kỳ trước | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Tổng giá trị Lũy kế đến hiện tại | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Tổng giá trị còn lại | Tự tính | tự tính | - | Khóa khi luôn khóa trên một số màn hình |
| Ghi chú | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Nhà Thầu | Tự lấy | lấy từ Hợp đồng nhà thầu phụ | - | Khóa khi luôn khóa trên một số màn hình |
| Progress Report Approver | Tự lấy | lấy từ Hợp đồng nhà thầu phụ | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khách hàng | Chứng từ cho khách hàng |
| Nhà thầu | Chứng từ cho nhà thầu |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang trong quá trình soạn thảo |
| Đã gửi | Chứng từ đã được gửi đi |
| Đã duyệt | Chứng từ đã được phê duyệt |
| Đã từ chối | Chứng cứ bị từ chối |

## Giá trị tự động điền

Lúc tạo mới:
- Tên báo cáo: mặc định get_default_name
- Trạng thái: mặc định Nháp
- Loại: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Hợp đồng bán hàng, Hợp đồng nhà thầu phụ, Ngày bắt đầu báo cáo, Ngày kết thúc báo cáo: hệ thống điền Các báo cáo sản lượng khác

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Dự án, Tiền tệ, Company, Tổng giá trị thực hiện đợt này

Khi bấm nút:
- Submit: ghi Trạng thái
- Approve: ghi Trạng thái
- Reject: ghi Trạng thái
- Draft: ghi Trạng thái

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Approve | ẩn khi Trạng thái khác Đã gửi | - | Tùy chỉnh Xboss | có |
| Reject | ẩn khi Trạng thái là Đã từ chối | - | Tùy chỉnh Xboss | có |
| Draft | ẩn khi Trạng thái khác Đã từ chối | - | Tùy chỉnh Xboss | có |

#### Submit
- Kích hoạt: nút Submit trên Báo Cáo Sản Lượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Nháp.
- Các bước xử lý:
  1. Cập nhật Trạng thái thành Đã gửi.
  2. Thực hiện hành động gửi sản phẩm tùy chỉnh.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Đã gửi; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Reject
- Kích hoạt: nút Reject trên Báo Cáo Sản Lượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái là Đã từ chối.
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Đã từ chối.
  2. Hệ thống thực hiện hành động từ chối tùy chỉnh cho các sản phẩm bàn giao.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Draft
- Kích hoạt: nút Draft trên Báo Cáo Sản Lượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã từ chối.
- Các bước xử lý:
  1. Thiết lập Trạng thái thành Nháp
  2. Thực hiện hành động thiết lập lại cho các sản phẩm bàn giao (chưa xác định [?])
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Nháp; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Approve
- Kích hoạt: nút Approve trên Báo Cáo Sản Lượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã gửi.
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Đã duyệt.
  2. Hệ thống thực hiện các hành động bổ sung cho các sản phẩm bàn giao.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị thành Đã duyệt; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Nhân bản
- Kích hoạt: tự động khi nhân bản
- Ai được chạy: không có. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Báo Cáo Sản Lượng ở trạng thái Nháp, Đã gửi, Đã duyệt hoặc Đã từ chối. Thiếu thì hệ thống báo "You cannot duplicate a progress report."
- Các bước xử lý:
  1. Hệ thống ngăn chặn hành động nhân bản và hiển thị thông báo lỗi.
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
| Lưu thay đổi Ngày bắt đầu báo cáo, Ngày kết thúc báo cáo | "Week start date must be before week end date." | [?] |
| Lưu | "You cannot delete Project Progress Reports that are not in Draft state." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Nháp | Đã gửi | Đã duyệt | Đã từ chối |
| :--- | :--- | :--- | :--- | :--- |
| Tên báo cáo | Cho phép | Cho phép | Khóa | Khóa |
| Gói thầu | Cho phép | Cho phép | Khóa | Khóa |
| Loại | Cho phép | Cho phép | Khóa | Khóa |
| Hợp đồng bán hàng | Cho phép | Cho phép | Khóa | Khóa |
| Hợp đồng nhà thầu phụ | Cho phép | Cho phép | Khóa | Khóa |
| Ngày bắt đầu báo cáo | Cho phép | Cho phép | Khóa | Khóa |
| Ngày kết thúc báo cáo | Cho phép | Cho phép | Khóa | Khóa |
| Các báo cáo sản lượng khác | Cho phép | Cho phép | Khóa | Khóa |
| Tổng giá trị thực hiện đợt này | Cho phép | Cho phép | Khóa | Khóa |
| Tổng giá trị Lũy kế kỳ trước | Cho phép | Cho phép | Khóa | Khóa |
| Tổng giá trị Lũy kế đến hiện tại | Cho phép | Cho phép | Khóa | Khóa |
| Tổng giá trị còn lại | Cho phép | Cho phép | Khóa | Khóa |
| Ghi chú | Cho phép | Cho phép | Khóa | Khóa |
| Nhà Thầu | Cho phép | Cho phép | Khóa | Khóa |

Người dùng có thể thêm hoặc sửa báo cáo khi trạng thái là Nháp hoặc Đã gửi.

Người dùng không thể xóa báo cáo ở bất kỳ trạng thái nào [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống chưa xác định các hành vi liên kết sang kế toán, kho, dự án hoặc lương khi phát sinh từ Báo Cáo Sản Lượng [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |
| Portal | có | có | có | - |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng dự án có quyền đọc, ghi, tạo và xóa báo cáo tiến độ dự án. Người dùng thuộc nhóm Cổng thông tin có quyền đọc, ghi và tạo báo cáo.

Quy tắc lọc bản ghi áp dụng cho mọi người để đảm bảo dữ liệu đa công ty, chỉ hiển thị bản ghi thuộc công ty đang chọn hoặc không thuộc công ty nào. Đối với nhóm Người dùng dự án, hệ thống lọc thêm các bản ghi mà người dùng là chủ sở hữu, là thành viên dự án, hoặc có quyền liên quan đến đơn mua hàng và đơn bán hàng. Nhóm Quản trị dự án có quyền xem toàn bộ bản ghi. Đối với nhóm Cổng thông tin, hệ thống chỉ cho phép xem bản ghi thuộc quyền quản lý của đối tác.

Hệ thống có trường Công ty và áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm quyền của người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Vai trò Người dùng dự án có quyền quản lý báo cáo dự án [?].
Vai trò Cổng thông tin có quyền xem báo cáo dự án [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các báo cáo sản lượng khác | Danh sách dòng con của chứng từ | Báo cáo Sản Lượng |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-008 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và lưu trữ dữ liệu của trường Công ty. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_progress_report.md#trường) | Giữ nguyên vì trường này phục vụ việc lưu trữ dữ liệu và tính toán tự động dựa trên các đơn hàng hoặc dự án liên quan. |
| HT-DA-009 | Trường Mã số hợp đồng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Mã số hợp đồng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_progress_report.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/project_progress_report.md](../../_tech/du_an_thi_cong/project_progress_report.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
