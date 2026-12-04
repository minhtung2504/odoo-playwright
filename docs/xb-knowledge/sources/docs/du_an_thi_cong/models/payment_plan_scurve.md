---
title: Kế hoạch sản lượng thanh toán
linh_vuc: Dự án & Thi công
loai: chung_tu
model: deliverable.payment.plan
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Kế hoạch sản lượng thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch sản lượng thanh toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp đến Đã xác nhận hoặc Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Generate, Confirm, Reset to Draft, Cancel Plan, Generate Sample, unlink lines, Refresh
- [Chặn chính](#quy-tắc-chặn): Lines already exist, Missing date, Generate lines first, Missing total project amount
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kế hoạch sản lượng thanh toán: Làm thế nào để tạo các dòng kế hoạch?
Cách hỏi khác: Cách tạo dòng kế hoạch; Cách chạy Generate
Người dùng nhấn nút Generate để hệ thống cập nhật các dòng kế hoạch. Điều kiện là bản ghi phải ở trạng thái khác Nháp. Xem mục Generate.

#### Kế hoạch sản lượng thanh toán: Tại sao không bấm được nút Generate Sample?
Cách hỏi khác: Lỗi Generate Sample; Tại sao không tạo được mẫu
Hệ thống báo lỗi "Generate lines first" nếu chưa có dòng chi tiết hoặc báo "Missing total project amount" nếu tổng số tiền dự án bằng 0. Điều kiện để thực hiện là trạng thái khác Nháp và phải có dữ liệu dòng chi tiết. Xem mục Generate Sample.

#### Kế hoạch sản lượng thanh toán: Làm thế nào để xác nhận kế hoạch?
Cách hỏi khác: Cách xác nhận; Nút Confirm làm gì
Hệ thống chuyển trạng thái của bản ghi sang Đã xác nhận khi người dùng nhấn nút Confirm. Điều kiện thực hiện là trạng thái hiện tại phải khác Nháp. Xem mục Confirm.

#### Kế hoạch sản lượng thanh toán: Làm thế nào để xóa các dòng sản lượng?
Cách hỏi khác: Cách xóa dòng; Nút unlink lines
Hệ thống xóa các dòng sản lượng liên quan đến bản ghi hiện tại khi người dùng nhấn nút unlink lines. Điều kiện thực hiện là trạng trị khác Nháp. Xem mục unlink lines.

#### Kế hoạch sản lượng thanh toán: Tại sao hệ thống báo "Lines already exist" khi bấm Generate?
Cách hỏi khác: Lỗi Lines already exist; Tại sao không Generate được
Hệ thống báo lỗi này khi các dòng kế hoạch đã tồn tại trong hệ thống. Điều kiện thực hiện là hệ thống kiểm tra sự tồn tại của dòng trước khi tạo mới. Xem mục Generate.

#### Kế hoạch sản lượng thanh toán: Làm thế nào để hủy kế hoạch?
Cách hỏi khác: Cách hủy bản ghi; Nút Cancel Plan
Hệ thống cập nhật trạng thái của bản ghi thành Đã hủy khi người dùng nhấn nút Cancel Plan. Điều kiện thực hiện là trạng thái hiện tại của bản ghi phải là Đã hủy. Xem mục Cancel Plan.

#### Kế hoạch sản lượng thanh toán: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Tạo mới tự điền gì?; Các trường mặc định khi tạo mới
Trạng thái mặc định là Nháp, Chế độ S-Curve mặc định tính lúc tạo mới và Ngày đầu tuần mặc định là Thứ Hai. Xem mục Giá trị tự động điền.

#### Kế hoạch sản lượng thanh toán: Khi chọn Loại hợp đồng hoặc Hợp đồng chủ đầu tư thì hệ thống điền gì?
Cách hỏi khác: Đổi Loại hợp đồng thì hiện gì?; Chọn Hợp đồng chủ đầu tư tự điền gì
Hệ thống tự điền Từ ngày và Đến ngày. Xem mục Giá trị tự động điền.

#### Kế hoạch sản lượng thanh toán: Ai có quyền thực hiện các thao tác trên Kế hoạch thanh toán sản phẩm?
Cách hỏi khác: Ai được làm?; Phân quyền cho Kế hoạch thanh toán sản phẩm
Người dùng thuộc nhóm Người dùng dự án có quyền Đọc, Ghi, Tạo và Xóa đối với Kế hoạch thanh toán sản phẩm. Tuy nhiên, quy tắc lọc bản ghi quy định nhóm này không được xóa bản ghi có trạng thái là Xác nhận. Xem mục Phân quyền.

#### Kế hoạch sản lượng thanh toán: Nút Reset to Draft có tác dụng gì?
Cách hỏi khác: Reset to Draft làm gì?; Cách dùng nút Reset to Draft
Hệ thống chuyển Trạng thái về Nháp khi trạng thái hiện tại khác Đã xác nhận. Xem mục Reset to Draft.

#### Kế hoạch sản lượng thanh toán: Hệ thống báo lỗi gì khi bấm nút Generate Sample nếu chưa có dòng chi tiết?
Cách hỏi khác: Lỗi Generate Sample khi thiếu dòng?; Báo lỗi gì khi Generate Sample
Hệ thống báo "Generate lines first". Xem mục Generate Sample.

#### Kế hoạch sản lượng thanh toán: Các trường nào bị khóa khi trạng thái là Đã xác nhận?
Cách hỏi khác: Đã xác nhận khóa gì?; Trạng thái Đã xác nhận sửa được gì không
Các trường Tên, Loại hợp đồng, Từ ngày, Đến ngày, Hợp đồng chủ đầu tư, Hợp đồng nhà thầu phụ, Đối tác, Dự án, Các dòng kế hoạch, Ngày đầu tuần và Hệ số chuyển đổi chi phí bị khóa. Trường Đối tác bị khóa trên một số màn hình [?]. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Truy cập menu Jobs ‣ Partner ‣ Payment Plan để thực hiện cấu hình.

Các danh mục cần khai báo trước gồm:
*   Hợp đồng chủ đầu tư
*   Hợp đồng nhà thầu phụ
*   Đối tác
*   Dự án
*   Tiền tệ

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã xác nhận / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã xác nhận | Confirm | - | Trạng thái khác Nháp |
| Đã xác nhận | Nháp | Reset to Draft | - | Trạng thái khác Đã xác nhận |
| Đã hủy | Đã hủy | Cancel Plan | - | Trạng thái là Đã hủy |

Các bước chính của chức năng:
1. Tạo kế hoạch sản lượng thanh toán ở trạng thái Nháp.
2. Nhấn nút Generate để tạo Các dòng kế hoạch.
3. Nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
4. Nhấn nút Reset to Draft để đưa trạng thái về Nháp khi trạng thái hiện tại không phải là Đã xác nhận.
5. Nhấn nút Cancel Plan khi trạng thái là Đã hủy.
6. Nhấn nút Refresh khi không có Các dòng kế hoạch.
7. Nhấn nút Generate Sample hoặc unlink lines khi trạng thái khác Nháp.

> **Lưu ý:** Các nút Generate, Confirm, Reset to Draft, Cancel Plan, Generate Sample và unlink lines chỉ hiển thị khi trạng thái khác Nháp.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Payment Plan.
2. Nhấn nút tạo mới để tạo Kế hoạch sản lượng thanh toán.
3. Nhập các thông tin bắt buộc:
    - Tên
    - Loại hợp đồng
    - Từ ngày
    - Đến ngày
    - Dự án
4. Nhấn lưu để lưu bản ghi với trạng thái Nháp.

### Xác nhận
1. Mở bản ghi Kế hoạch sản lượng thanh toán.
2. Kiểm tra các thông tin cần thiết.
3. Nhấn nút Confirm.
4. Hệ thống cập nhật Trạng thái của bản ghi.

### Hủy
1. Mở bản ghi Kế hoạch sản lượng thanh toán có trạng thái là Đã hủy.
2. Nhấn nút Cancel Plan.
3. Hệ thống thực hiện hành động hủy.

### Generate
1. Mở bản ghi Kế hoạch sản lượng thanh toán có trạng thái khác Nháp.
2. Nhấn nút Generate.
3. Hệ thống cập nhật Các dòng kế hoạch.

### Generate Sample
1. Mở bản ghi Kế hoạch sản lượng thanh toán có trạng thái khác Nháp.
2. Nhấn nút Generate Sample.

### unlink lines
1. Mở bản ghi Kế hoạch sản lượng thanh toán có trạng thái khác Nháp.
2. Nhấn nút unlink lines.

### Reset to Draft
1. Mở bản ghi Kế hoạch sản lượng thanh toán có trạng thái khác Đã xác nhận.
2. Nhấn nút Reset to Draft.
3. Hệ thống cập nhật Trạng thái về Nháp.

### Refresh
1. Mở bản ghi Kế hoạch sản lượng thanh toán.
2. Nhấn nút Refresh khi không có Các dòng kế hoạch.

## Kịch bản minh họa

Kịch bản này mô tả việc tạo kế hoạch sản lượng thanh toán từ một dự án có tổng số tiền xác định và phân bổ đều theo từng tháng.

1. Tạo Kế hoạch sản lượng thanh toán ở trạng thái Nháp.
2. Nhập các dòng chi tiết với ngày bắt đầu và ngày kết thúc. Giả sử Tổng số tiền dự án là 100.000.000 (số liệu minh họa).
3. Nhấn nút Generate để hệ thống tạo các dòng kế hoạch. Chọn chế độ đường cong là theo tháng.
4. Hệ thống kiểm tra và tạo các dòng kế hoạch từ ngày bắt đầu đến ngày kết thúc, mỗi dòng tương ứng với một tháng.
5. Nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
6. Nhấn nút Generate Sample để hệ thống tính toán trọng số dựa trên đường cong S đơn giản và phân bổ số tiền.
   - Hệ thống lấy Tổng số tiền dự án từ trường Tổng số tiền dự án.
   - Hệ thống tính toán trọng số và tạo kế hoạch nhà đầu tư bằng cách lấy trọng số nhân với giá trị ngẫu nhiên từ 0.75 đến 1.25, sau đó chuẩn hóa về tổng bằng Tổng số tiền dự án.
   - Hệ thống cập nhật các trường: Phần trăm kế hoạch, Số tiền kế hoạch, Số tiền kế hoạch thanh toán đợt (lấy từ Số tiền kế hoạch nhân với 0.8) và Số tiền kế hoạch nhà đầu tư.
7. Kết quả: Các dòng kế hoạch được cập nhật với số liệu mới. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kế hoạch sản lượng thanh toán: Cập nhật kế hoạch từ trạng thái Đã xác nhận

Kịch bản này mô tả việc điều chỉnh kế hoạch khi các thông số ban đầu thay đổi sau khi đã xác nhận.

1. Bắt đầu với một Kế hoạch sản lượng thanh toán ở trạng thái Đã xác nhận.
2. Nhấn nút Reset to Draft để đưa trạng thái về Nháp.
   - Hệ thống chuyển trạng thái về Nháp.
3. Nhấn nút Generate để cập nhật lại các dòng kế hoạch.
   - Hệ thống kiểm tra nếu các dòng kế hoạch đã tồn tại thì báo lỗi "Lines already exist".
   - Hệ thống kiểm tra nếu ngày bắt đầu hoặc ngày kết thúc trống thì báo lỗi "Missing date".
   - Hệ thống xác định loại chế độ đường cong (theo tháng hoặc theo tuần) và cập nhật các dòng kế hoạch dựa trên kết quả tính toán mới.
4. Nhấn nút Confirm để chuyển trạng thái về Đã xác nhận.
5. Kết quả: Các dòng kế hoạch được cập nhật theo thông tin mới. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (15 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của hợp đồng. | Tùy chỉnh Xboss |
| Loại hợp đồng | Contract Type | Chọn loại hợp đồng. | Tùy chỉnh Xboss |
| Từ ngày | From Date | Xác định ngày bắt đầu. | Tùy chỉnh Xboss |
| Đến ngày | To Date | Xác định ngày kết thúc. | Tùy chỉnh Xboss |
| Hợp đồng chủ đầu tư | Customer Contract | Liên kết với hợp đồng của chủ đầu tư. | Tùy chỉnh Xboss |
| Hợp đồng nhà thầu phụ | Subcontractor Contract | Liên kết với hợp đồng của nhà thầu phụ. | Tùy chỉnh Xboss |
| Đối tác | Partner | Chọn đối tác liên quan. | Tùy chỉnh Xboss |
| Dự án | Project | Nhập dự án liên quan. | Tùy chỉnh Xboss |
| Các dòng kế hoạch | Lines | Danh sách các dòng kế hoạch. | Tùy chỉnh Xboss |
| Trạng thái | Status | Xem trạng thái hiện tại. | Tùy chỉnh Xboss |
| Tổng giá trị dự án | Total Project Amount | Nhập tổng giá trị dự án. | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Chế độ S-Curve | S-Curve Mode | Chọn chế độ S-Curve. | Tùy chỉnh Xboss |
| Ngày đầu tuần | First Day of Week | Xác định ngày đầu tuần. | Tùy chỉnh Xboss |
| Hệ số chuyển đổi chi phí | Cost Conversion Rate | Nhập hệ số chuyển đổi chi phí. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Loại hợp đồng | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Từ ngày | Người dùng nhập | điền khi đổi Loại hợp đồng, Hợp đồng chủ đầu tư, Hợp đồng nhà thầu phụ | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Đến ngày | Người dùng nhập | điền khi đổi Loại hợp đồng, Hợp đồng chủ đầu tư, Hợp đồng nhà thầu phụ | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Hợp đồng chủ đầu tư | Người dùng nhập | - | Khi Loại hợp đồng là Hợp đồng chủ đầu tư | Khóa khi Trạng thái khác Nháp |
| Hợp đồng nhà thầu phụ | Người dùng nhập | - | Khi Loại hợp đồng là Hợp đồng nhà thầu phụ | Khóa khi Trạng thái khác Nháp |
| Đối tác | Tự tính | tự tính từ Loại hợp đồng (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Dự án | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Các dòng kế hoạch | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Trạng thái | Người dùng nhập | mặc định Nháp | - | Luôn sửa được |
| Tổng giá trị dự án | Tự tính | tự tính từ Loại hợp đồng (có lưu) | - | Luôn sửa được |
| Tiền tệ | Tự tính | tự tính từ Loại hợp đồng (có lưu) | - | Luôn sửa được |
| Chế độ S-Curve | Hệ thống điền | mặc định tính lúc tạo mới [Code] | - | Không sửa tay |
| Ngày đầu tuần | Người dùng nhập | mặc định Thứ Hai | - | Khóa khi Trạng thái khác Nháp |
| Hệ số chuyển đổi chi phí | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |

### Trường lựa chọn

Giá trị của Loại hợp đồng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hợp đồng chủ đầu tư | Hợp đồng với chủ đầu tư |
| Hợp đồng nhà thầu phụ | - |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang được soạn thảo |
| Đã xác nhận | Chứng từ đã được phê duyệt |
| Đã hủy | Chứng từ bị hủy bỏ |

Giá trị của Chế độ S-Curve:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Month | Theo dõi theo tháng |
| Week | Theo dõi theo tuần |

Giá trị của Ngày đầu tuần:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thứ Hai | Ngày bắt đầu tuần làm việc |
| Thứ Ba | Nháp |
| Thứ Tư | Nháp |
| Thứ Năm | Nháp |
| Thứ Sáu | Nháp |
| Thứ Bảy | Nháp |
| Chủ Nhật | Nháp |

## Giá trị tự động điền

Lúc tạo mới:
- Trạng thái: mặc định Nháp
- Chế độ S-Curve: mặc định tính lúc tạo mới [Code]
- Ngày đầu tuần: mặc định Thứ Hai

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại hợp đồng, Hợp đồng chủ đầu tư, Hợp đồng nhà thầu phụ: hệ thống điền Từ ngày, Đến ngày

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Đối tác, Tổng giá trị dự án, Tiền tệ

Khi bấm nút:
- Generate: ghi Các dòng kế hoạch
- Confirm: ghi Trạng thái
- Reset to Draft: ghi Trạng thái

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Generate | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Refresh | ẩn khi không Các dòng kế hoạch | - | Tùy chỉnh Xboss | có |
| Generate Sample | ẩn khi Trạng thái khác Nháp | no one | Tùy chỉnh Xboss | có |
| unlink lines | ẩn khi Trạng thái khác Nháp | no one | Tùy chỉnh Xboss | có |
| Confirm | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Reset to Draft | ẩn khi Trạng thái khác Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Cancel Plan | ẩn khi Trạng thái là Đã hủy | - | Tùy chỉnh Xboss | có |

#### Reset to Draft
- Kích hoạt: nút Reset to Draft trên Kế hoạch sản lượng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã xác nhận.
- Các bước xử lý:
  1. Hệ thống chuyển Trạng thái về Nháp.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Generate Sample
- Kích hoạt: nút Generate Sample trên Kế hoạch sản lượng thanh toán
- Ai được chạy: mọi người. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái khác Nháp. Nếu không có dòng chi tiết, hệ thống báo "Generate lines first". Nếu tổng số tiền dự án bằng 0, hệ thống báo "Missing total project amount"
- Các bước xử lý:
  1. Hệ thống lấy danh sách các dòng chi tiết và sắp xếp theo ngày từ.
  2. Hệ thống tính toán trọng số dựa trên đường cong S đơn giản.
  3. Hệ thống tạo kế hoạch nhà đầu tư bằng cách lấy trọng số nhân với giá trị ngẫu nhiên trong khoảng từ 0.75 đến 1.25, sau đó chuẩn hóa về tổng bằng tổng số tiền dự án.
  4. Hệ thống cập nhật các trường sau cho mỗi dòng chi tiết:
     - Phần trăm kế hoạch lấy từ trọng số tương ứng.
     - Số tiền kế hoạch lấy từ tổng số tiền dự án nhân với tỷ lệ phần trăm kế hoạch.
     - Số tiền kế hoạch thanh toán đợt lấy từ số tiền kế hoạch nhân với 0.8.
     - Số tiền kế hoạch nhà đầu tư lấy từ tổng số tiền dự án nhân với giá trị kế hoạch nhà đầu tư tương ứng.
- Dữ liệu tự lấy: tổng số tiền dự án lấy từ trường Tổng số tiền dự án
- Kết quả: các trường Phần trăm kế hoạch, Số tiền kế hoạch, Số tiền kế hoạch thanh toán đợt, Số tiền kế hoạch nhà đầu tư được cập nhật; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Generate
- Kích hoạt: nút Generate trên Kế hoạch sản lượng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Nháp. Thiếu thì hệ thống báo "Lines already exist" hoặc "Missing date"
- Các bước xử lý:
  1. Kiểm tra nếu các dòng kế hoạch đã tồn tại thì báo lỗi "Lines already exist"
  2. Kiểm tra nếu ngày bắt đầu hoặc ngày kết thúc trống thì báo lỗi "Missing date"
  3. Xác định loại chế độ đường cong:
     - Nếu là theo tháng: Hệ thống tạo các dòng kế hoạch từ ngày bắt đầu đến ngày kết thúc, mỗi dòng tương ứng với một tháng.
     - Nếu là theo tuần: Hệ thống xác định ngày bắt đầu dựa trên cấu hình ngày bắt đầu trong tuần, sau đó tạo các dòng kế hoạch từ ngày bắt đầu đến ngày kết thúc, mỗi dòng tương ứng với một tuần.
  4. Cập nhật các dòng kế hoạch dựa trên kết quả tính toán
- Dữ liệu tự lấy: Các dòng kế hoạch lấy từ kết quả tính toán dựa trên ngày bắt đầu, ngày kết thúc và chế độ đường cong
- Kết quả: Các dòng kế hoạch được cập nhật; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Kế hoạch sản lượng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Nháp.
- Các bước xử lý:
  1. Hệ thống chuyển Trạng thái sang Đã xác nhận.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi giá trị thành Đã xác nhận; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### unlink lines
- Kích hoạt: nút unlink lines trên Kế hoạch sản lượng thanh toán
- Ai được chạy: mọi người. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái khác Nháp.
- Các bước xử lý:
  1. Hệ thống xóa các dòng sản lượng liên quan đến bản ghi hiện tại.
- Dữ liệu tự lấy: -
- Kết quả: Các dòng sản lượng bị xóa; không có chứng từ nào được sinh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Refresh
- Kích hoạt: nút Refresh trên Kế hoạch sản lượng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: không có các dòng kế hoạch.
- Các bước xử lý:
  1. Hệ thống tính toán lại kế hoạch nhà đầu tư
  2. Hệ thống tính toán lại kế hoạch
  3. Hệ thống tính toán lại số lượng thực tế
  4. Hệ thống tính toán lại số lượng thực tế theo đơn vị sản phẩm
  5. Hệ thống tính toán lại số lượng đã thanh toán
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel Plan
- Kích hoạt: nút Cancel Plan trên Kế hoạch sản lượng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái là Đã hủy. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái của Kế hoạch sản lượng thanh toán thành Đã hủy
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Đã hủy; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Generate | "Lines already exist" | [?] |
| Bấm nút Generate | "Missing date" | [?] |
| Bấm nút Generate Sample | "Generate lines first" | [?] |
| Bấm nút Generate Sample | "Missing total project amount" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tên | Nháp | Cho phép sửa |
| Tên | Đã xác nhận | Khóa |
| Tên | Đã hủy | Khóa |
| Loại hợp đồng | Nháp | Cho phép sửa |
| Loại hợp đồng | Đã xác nhận | Khóa |
| Loại hợp đồng | Đã hủy | Khóa |
| Từ ngày | Nháp | Cho phép sửa |
| Từ ngày | Đã xác nhận | Khóa |
| Từ ngày | Đã hủy | Khóa |
| Đến ngày | Nháp | Cho phép sửa |
| Đến ngày | Đã xác nhận | Khóa |
| Đến ngày | Đã hủy | Khóa |
| Hợp đồng chủ đầu tư | Nháp | Cho phép sửa |
| Hợp đồng chủ đầu tư | Đã xác nhận | Khóa |
| Hợp đồng chủ đầu tư | Đã hủy | Khóa |
| Hợp đồng nhà thầu phụ | Nháp | Cho phép sửa |
| Hợp đồng nhà thầu phụ | Đã xác nhận | Khóa |
| Hợp đồng nhà thầu phụ | Đã hủy | Khóa |
| Đối tác | Nháp | Cho phép sửa |
| Đối tác | Đã xác nhận | Khóa |
| Đối tác | Đã hủy | Khóa |
| Dự án | Nháp | Cho phép sửa |
| Dự án | Đã xác nhận | Khóa |
| Dự án | Đã hủy | Khóa |
| Các dòng kế hoạch | Nháp | Cho phép sửa |
| Các dòng kế hoạch | Đã xác nhận | Khóa |
| Các dòng kế hoạch | Đã hủy | Khóa |
| Chế độ S-Curve | Nháp | Không sửa tay |
| Chế độ S-Curve | Đã xác nhận | Không sửa tay |
| Chế độ S-Curve | Đã hủy | Không sửa tay |
| Ngày đầu tuần | Nháp | Cho phép sửa |
| Ngày đầu tuần | Đã xác nhận | Khóa |
| Ngày đầu tuần | Đã hủy | Khóa |
| Hệ số chuyển đổi chi phí | Nháp | Cho phép sửa |
| Hệ số chuyển đổi chi phí | Đã xác nhận | Khóa |
| Hệ số chuyển đổi chi phí | Đã hủy | Khóa |

Người dùng có thể thêm hoặc sửa các thông tin trong Kế hoạch sản lượng thanh toán khi trạng thái là Nháp. Các trường như Tên, Loại hợp đồng, Từ ngày, Đến ngày, Hợp đồng chủ đầu tư, Hợp đồng nhà thầu phụ, Dự án, Các dòng kế hoạch, Ngày đầu tuần và Hệ số chuyển đổi chi phí bị khóa khi trạng thái khác Nháp. Trường Đối tác bị khóa trên một số màn hình [?]. Trường Chế độ S-Curve không cho phép sửa thủ công.

Người dùng không thể xóa chứng từ ở bất kỳ trạng thái nào [?].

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
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng dự án có quyền Đọc, Ghi, Tạo và Xóa đối với Kế hoạch thanh toán sản phẩm. Quy tắc lọc bản ghi áp dụng cho nhóm Người dùng dự án quy định không được xóa bản ghi có trạng thái là Xác nhận.

Hệ thống kiểm tra quyền truy cập theo cơ chế gộp: quyền truy cập mẫu được gộp qua các nhóm, trong khi các quy tắc lọc toàn cục phải thỏa mãn đồng thời và quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Đối với đa công ty, hệ thống không có trường Công ty trên mẫu và không có quy tắc lọc theo công ty [?].

Các nút Tạo mẫu và Xóa dòng bị ẩn dựa trên nhóm quyền. Các chức năng chạy quyền hệ thống vượt phân quyền chưa được xác định [?]. Vai trò của Người dùng dự án là thực hiện các thao tác trên Kế hoạch thanh toán sản phẩm nhưng bị hạn chế xóa khi trạng thái đã xác nhận.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các dòng kế hoạch | Danh sách dòng con của chứng từ | Dòng kế hoạch sản lượng thanh toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/deliverable_payment_plan.md](../../_tech/du_an_thi_cong/deliverable_payment_plan.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
