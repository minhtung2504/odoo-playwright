---
title: Kế hoạch sản lượng thanh toán
linh_vuc: Dự án & Thi công
loai: chung_tu
model: deliverable.payment.plan
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Kế hoạch sản lượng thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kế hoạch sản lượng thanh toán là chứng từ dùng để lập kế hoạch thanh toán sản lượng.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp sang Đã xác nhận hoặc Đã hủy.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Các nút bao gồm Generate, Generate Sample, Confirm, Reset to Draft, Cancel Plan, unlink lines và Refresh.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi bấm nút Generate hoặc Generate Sample nếu thiếu dữ liệu.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kế hoạch sản lượng thanh toán: Làm thế nào để đưa chứng từ về trạng thái Nháp?
Cách hỏi khác: Cách đưa bản ghi về bản nháp; Reset về Nháp như thế nào?
Nhấn nút Reset to Draft khi chứng từ ở trạng thái khác Đã xác nhận. Hệ thống sẽ chuyển Trạng thái về Nháp.
Xem mục Reset to Draft.

#### Kế hoạch sản lượng thanh toán: Nút Generate Sample có tác dụng gì?
Cách hỏi khác: Nút Generate Sample dùng để làm gì?; Chức năng của Generate Sample là gì?
Nút này dùng để tạo ra kế hoạch nhà đầu tư dựa trên trọng số đường cong S. Hệ thống tính toán trọng số cho từng dòng, nhân với biến ngẫu nhiên từ 0.75 đến 1.25 và chuẩn hóa tổng bằng với Tổng số tiền dự án.
Xem mục Generate Sample.

#### Kế hoạch sản lượng thanh toán: Tại sao không bấm được nút Generate Sample?
Cách hỏi khác: Tại sao báo lỗi khi bấm Generate Sample?; Lỗi Generate lines first là gì?
Hệ thống yêu cầu trạng thái phải khác Nháp, phải có dòng chi tiết và Tổng số tiền dự án phải có giá trị. Nếu thiếu các điều kiện này, hệ thống sẽ báo lỗi "Generate lines first" hoặc "Missing total project amount".
Xem mục Generate Sample.

#### Kế hoạch sản lượng thanh toán: Nút Generate có chức năng gì?
Cách hỏi khác: Cách tạo dòng kế hoạch tự động; Nút Generate dùng để làm gì?
Nút này tự động tạo các dòng kế hoạch dựa trên chế độ đường cong (theo tháng hoặc theo tuần). Nếu chọn theo tháng, hệ thống tạo dòng cho mỗi tháng từ ngày bắt đầu đến ngày kết thúc. Nếu chọn theo tuần, hệ thống tạo dòng cho mỗi tuần dựa trên cấu hình ngày bắt đầu trong tuần.
Xem mục Generate.

#### Kế hoạch sản lượng thanh toán: Làm thế nào để xóa các dòng sản lượng?
Cách hỏi khác: Cách xóa dòng chi tiết; Nút unlink lines dùng để làm gì?
Nhấn nút unlink lines khi trạng thái khác Nháp. Hệ thống sẽ xóa các dòng sản lượng liên quan đến bản ghi hiện tại.
Xem mục unlink lines.

#### Kế hoạch sản lượng thanh toán: Tại sao không thể sửa các trường khi trạng thái đã xác nhận?
Cách hỏi khác: Tại sao các trường bị khóa?; Tại sao không sửa được tên và loại hợp đồng?
Các trường như Tên, Loại hợp đồng, Từ ngày, Đến ngày, Hợp đồng chủ đầu tư, Hợp đồng nhà thầu phụ, Dự án, Các dòng kế hoạch, Ngày đầu tuần và Hệ số chuyển đổi chi phí bị khóa khi trạng thái khác Nháp.
Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch sản lượng thanh toán: Làm thế nào để cập nhật lại các giá trị cho các dòng kế hoạch?
Cách hỏi khác: Cách làm mới dòng kế hoạch; Nút Refresh dùng để làm gì?
Nhấn nút Refresh khi không có các dòng kế hoạch. Hệ thống sẽ tính toán lại các giá trị bao gồm: kế hoạch nhà đầu tư, kế hoạch tài khoản, số lượng thực tế, số lượng thực tế nội bộ và số lượng thực tế đã thanh toán.
Xem mục Refresh.

#### Kế hoạch sản lượng thanh toán: Khi chọn Loại hợp đồng, hệ thống điền những trường nào?
Cách hỏi khác: Đổi Loại hợp đồng thì trường nào tự nhảy?; Chọn Loại hợp đồng thì hệ thống điền gì?
Hệ thống tự điền Từ ngày và Đến ngày. Xem mục Giá trị tự động điền.

#### Kế hoạch sản lượng thanh toán: Các trường nào bị khóa khi trạng thái là Đã xác nhận?
Cách hỏi khác: Trạng thái Đã xác nhận thì sửa được gì?; Đã xác nhận thì khóa những trường nào?
Các trường Tên, Loại hợp đồng, Từ ngày, Đến ngày, Hợp đồng chủ đầu tư, Hợp đồng nhà thầu phụ, Đối tác, Dự án, Các dòng kế hoạch, Ngày đầu tuần và Hệ số chuyển đổi chi phí bị khóa. Xem mục Sửa và xóa theo trạng thái.

#### Kế hoạch sản lượng thanh toán: Nút Generate Sample tính toán các giá trị như thế nào?
Cách hỏi khác: Cách tính của nút Generate Sample; Công thức của Generate Sample là gì?
Hệ thống lấy danh sách các dòng chi tiết, sắp xếp theo Ngày bắt đầu, tính toán trọng số dựa trên đường cong S (hình chuông) cho từng dòng, tạo ra kế hoạch nhà đầu tư bằng cách lấy trọng trọng số nhân với biến ngẫu nhiên từ 0.75 đến 1.25, sau đó chuẩn hóa tổng bằng với Tổng số tiền dự án. Các trường Phần trăm kế hoạch, Số tiền kế hoạch, Số tiền kế hoạch thanh toán và Số tiền kế hoạch nhà đầu tư sẽ thay đổi giá trị. Ví dụ số liệu minh họa: Nếu Tổng số tiền dự án là 100, hệ thống sẽ chuẩn hóa tổng các giá trị kế hoạch nhà đầu tư bằng 100. Xem mục Nút bấm và chức năng.

#### Kế hoạch sản lượng thanh toán: Nút Generate tạo ra các dòng kế hoạch như thế nào?
Cách hỏi khác: Cách hoạt động của nút Generate; Nút Generate làm gì?
Hệ thống xác định chế độ đường cong: nếu là theo tháng, hệ thống tự động tạo các dòng kế hoạch từ ngày bắt đầu đến ngày kết thúc, mỗi dòng tương ứng với một tháng; nếu là theo tuần, hệ thống xác định ngày bắt đầu dựa trên cấu hình ngày bắt đầu trong tuần, sau đó tạo các dòng kế hoạch từ ngày bắt đầu đến ngày kết thúc, mỗi dòng tương ứng với một tuần. Xem mục Nút bấm và chức năng.

#### Kế hoạch sản lượng thanh toán: Ai có quyền thực hiện các thao tác trên chứng từ này?
Cách hỏi khác: Ai được quyền làm?; Phân quyền cho Kế hoạch sản lượng thanh toán như thế nào?
Người dùng thuộc nhóm Người dùng dự án có quyền Đọc, Ghi, Tạo và Xóa bản ghi Kế hoạch thanh toán sản phẩm. Tuy nhiên, nhóm này bị hạn chế xóa bản ghi khi trạng thái là Xác nhận. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Truy cập menu Jobs ‣ Partner ‣ Payment Plan để thực hiện cấu hình.

Các danh mục cần khai báo trước gồm:
*   Hợp đồng chủ đầu tư
*   Hợp đồng nhà thầu phụ
*   Đối tác
*   Dự án
*   Tiền tệ

Không có tham số cần bật.

Không có cách cấp số chứng từ.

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
3. Nhấn nút Refresh khi không có Các dòng kế hoạch.
4. Nhấn nút Generate Sample khi trạng thái khác Nháp.
5. Nhấn nút unlink lines khi trạng thái khác Nháp.
6. Nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận khi trạng thái khác Nháp.
7. Nhấn nút Reset to Draft để chuyển trạng thái về Nháp khi trạng thái khác Đã xác nhận.
8. Nhấn nút Cancel Plan khi trạng thái là Đã hủy.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Payment Plan.
2. Chọn tạo mới chứng từ Kế hoạch sản lượng thanh toán.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Loại hợp đồng
   - Từ ngày
   - Đến ngày
   - Dự án
4. Nhấn lưu để tạo bản ghi với trạng thái Nháp.

### Xác nhận
1. Mở chứng từ Kế hoạch sản lượng thanh toán ở trạng thái khác Nháp.
2. Nhấn nút Confirm.
3. Hệ thống cập nhật Trạng thái của chứng từ.

### Hủy
1. Mở chứng từ Kế hoạch sản lượng thanh toán ở trạng thái Đã hủy.
2. Nhấn nút Cancel Plan.
3. Hệ thống thực hiện hành động hủy.

### Đảo hoặc điều chỉnh
1. Mở chứng từ Kế hoạch sản lượng thanh toán ở trạng thái khác Nháp.
2. Nhấn nút Generate để cập nhật Các dòng kế hoạch.
3. Nhấn nút Refresh khi không có Các dòng kế hoạch.
4. Nhấn nút Generate Sample.
5. Nhấn nút unlink lines.
6. Nhấn nút Reset to Draft khi trạng thái khác Đã xác nhận để đưa chứng từ về trạng thái Nháp.

## Kịch bản minh họa

Kịch bản này mô tả việc tạo kế hoạch sản lượng thanh toán từ ngày bắt đầu đến ngày kết thúc với chế độ đường cong theo tháng.

1. Tạo Kế hoạch sản lượng thanh toán ở trạng thái Nháp với Tổng số tiền dự án là 100.000.000 (số liệu minh họa).
2. Nhấn nút Generate để hệ thống tự động tạo các dòng kế hoạch từ ngày bắt đầu đến ngày kết thúc với chế độ đường cong theo tháng.
3. Hệ thống tự động thêm các dòng kế hoạch vào danh sách.
4. Nhấn nút Generate Sample để hệ thống tính toán trọng số dựa trên đường cong S cho từng dòng.
5. Hệ thống cập nhật các trường sau cho mỗi dòng:
   - Phần trăm kế hoạch: trọng số của dòng đó nhân với 100 chia cho tổng trọng số.
   - Số tiền kế hoạch: Tổng số tiền dự án nhân với Phần trăm kế hoạch.
   - Số tiền kế hoạch thanh toán: Số tiền kế hoạch nhân với 0.8.
   - Số tiền kế hoạch nhà đầu tư: Tổng số tiền dự án nhân với giá trị kế hoạch nhà đầu tư tương ứng.
6. Nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
7. Hệ thống cập nhật bút toán Nợ/Có theo trường cấu hình.

### Kế hoạch sản lượng thanh toán: Cập nhật kế hoạch và điều chỉnh trạng thái

Kịch bản này mô tả việc cập nhật lại các dòng kế hoạch và đưa kế hoạch về trạng thái Nháp để chỉnh sửa.

1. Tạo Kế hoạch sản lượng thanh toán ở trạng thái Đã xác nhận với Tổng số tiền dự án là 200.000.000 (số liệu minh họa).
2. Nhấn nút Reset to Draft để chuyển trạng thái về Nháp.
3. Nhấn nút Generate để hệ thống kiểm tra và tạo lại các dòng kế hoạch mới dựa trên ngày bắt đầu và ngày kết thúc với chế độ đường cong theo tuần.
4. Hệ thống tự động thêm các dòng kế hoạch vào danh sách.
5. Nhấn nút Confirm để chuyển trạng thái sang Đã xác nhận.
6. Hệ thống cập nhật bút toán Nợ/Có theo trường cấu hình.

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
| Hợp đồng chủ đầu tư | Customer Contract | Liên kết với hợp đồng chủ đầu tư. | Tùy chỉnh Xboss |
| Hợp đồng nhà thầu phụ | Subcontractor Contract | Nhập hợp đồng nhà thầu phụ. | Tùy chỉnh Xboss |
| Đối tác | Partner | Chọn đối tác liên quan. | Tùy chỉnh Xboss |
| Dự án | Project | Nhập dự án liên quan. | Tùy chỉnh Xboss |
| Các dòng kế hoạch | Lines | Quản lý danh sách các dòng kế hoạch. | Tùy chỉnh Xboss |
| Trạng thái | Status | Theo dõi trạng thái hợp đồng. | Tùy chỉnh Xboss |
| Tổng giá trị dự án | Total Project Amount | - | Tùy chỉnh Xboss |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Chế độ S-Curve | S-Curve Mode | Chọn chế độ S-Curve. | Tùy chỉnh Xboss |
| Ngày đầu tuần | First Day of Week | Xác định ngày bắt đầu tuần. | Tùy chỉnh Xboss |
| Hệ số chuyển đổi chi phí | Cost Conversion Rate | Xác định hệ số chuyển đổi chi phí. | Tùy chỉnh Xboss |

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
| Thứ Ba | Ngày bắt đầu tuần làm việc |
| Thứ Tư | Ngày bắt đầu tuần làm việc |
| Thứ Năm | Ngày bắt đầu tiếp tuần làm việc |
| Thứ Sáu | Ngày bắt đầu tuần làm việc |
| Thứ Bảy | Ngày bắt đầu tuần tuần làm việc |
| Chủ Nhật | Ngày bắt đầu tuần làm việc |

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
- Kết quả: Trạng thái đổi thành Nháp; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Generate Sample
- Kích hoạt: nút Generate Sample trên Kế hoạch sản lượng thanh toán
- Ai được chạy: mọi người. Chạy với quyền hệ thống (bỏ qua phân quyền): có
- Điều kiện trước: Trạng thái khác Nháp; có dòng chi tiết; Tổng số tiền dự án phải có giá trị. Thiếu thì hệ thống báo "Generate lines first" hoặc "Missing total project amount"
- Các bước xử lý:
  1. Hệ thống lấy danh sách các dòng chi tiết, sắp xếp theo Ngày bắt đầu
  2. Hệ thống tính toán trọng số dựa trên đường cong S (hình chuông) cho từng dòng
  3. Hệ thống tạo ra kế hoạch nhà đầu tư bằng cách lấy trọng số nhân với biến ngẫu nhiên từ 0.75 đến 1.25, sau đó chuẩn hóa tổng bằng với Tổng số tiền dự án
  4. Hệ thống cập nhật các trường sau cho mỗi dòng:
     - Phần trăm kế hoạch: trọng số của dòng đó nhân với 100 chia cho tổng trọng số
     - Số tiền kế hoạch: Tổng số tiền dự án nhân với Phần trăm kế hoạch
     - Số tiền kế hoạch thanh toán: Số tiền kế hoạch nhân với 0.8
     - Số tiền kế hoạch nhà đầu tư: Tổng số tiền dự án nhân với giá trị kế hoạch nhà đầu tư tương ứng
- Dữ liệu tự lấy: Tổng số tiền dự án lấy từ trường Tổng số tiền dự án
- Kết quả: các trường Phần trăm kế hoạch, Số tiền kế hoạch, Số tiền kế hoạch thanh toán, Số tiền kế hoạch nhà đầu tư thay đổi giá trị; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Generate
- Kích hoạt: nút Generate trên Kế hoạch sản lượng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Nháp. Thiếu thì hệ thống báo "Lines already exist" hoặc "Missing date"
- Các bước xử lý:
  1. Kiểm tra nếu đã có dòng kế hoạch thì báo lỗi "Lines already exist"
  2. Kiểm tra nếu thiếu ngày bắt đầu hoặc ngày kết thúc thì báo lỗi "Missing date"
  3. Xác định chế độ đường cong:
     - Nếu là theo tháng: Hệ thống tự động tạo các dòng kế hoạch từ ngày bắt đầu đến ngày kết thúc, mỗi dòng tương ứng với một tháng.
     - Nếu là theo tuần: Hệ thống xác định ngày bắt đầu dựa trên cấu hình ngày bắt đầu trong tuần, sau đó tạo các dòng kế hoạch từ ngày bắt đầu đến ngày kết thúc, mỗi dòng tương ứng với một tuần.
  4. Hệ thống tự động thêm các dòng kế hoạch vào danh sách
- Dữ liệu tự lấy: Các dòng kế hoạch lấy từ dữ liệu tính toán dựa trên ngày bắt đầu, ngày kết thúc và chế độ đường cong
- Kết quả: Các dòng kế hoạch được cập nhật; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Kế hoạch sản lượng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Nháp.
- Các bước xử lý:
  1. Hệ thống cập nhật Trạng thái thành Đã xác nhận.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Đã xác nhận; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### unlink lines
- Kích hoạt: nút unlink lines trên Kế hoạch sản lượng thanh toán
- Ai được chạy: no one. Chạy với quyền hệ thống (bỏ qua phân quyền): có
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
  1. Hệ thống tính toán lại các giá trị cho các dòng kế hoạch bao gồm: kế hoạch nhà đầu tư, kế hoạch tài khoản, số lượng thực tế, số lượng thực tế nội bộ và số lượng thực tế đã thanh toán.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: các trường liên quan đến kế hoạch và thực tế được cập nhật; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel Plan
- Kích hoạt: nút Cancel Plan trên Kế hoạch sản lượng thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái là Đã hủy. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái của Kế hoạch sản lượng thanh toán thành Đã hủy
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi thành Đã hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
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

Người dùng có thể thêm hoặc sửa các thông tin trong chứng từ khi trạng thái là Nháp. Các trường như Tên, Loại hợp đồng, Từ ngày, Đến ngày, Hợp đồng chủ đầu tư, Hợp đồng nhà thầu phụ, Dự án, Các dòng kế hoạch, Ngày đầu tuần và Hệ số chuyển đổi chi phí bị khóa khi trạng thái khác Nháp. Trường Đối tác bị khóa trên một số màn hình [?]. Trường Chế độ S-Curve không cho phép sửa thủ công.

Người dùng chưa thể xóa chứng từ ở bất kỳ trạng thái nào [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng dự án có quyền Đọc, Ghi, Tạo và Xóa bản ghi Kế hoạch thanh toán sản phẩm.

Quy tắc lọc bản ghi áp dụng cho nhóm Người dùng dự án quy định không được xóa bản ghi có trạng thái là Xác nhận. Quy tắc này áp dụng cho mọi người trong nhóm. Hệ thống kiểm tra quyền truy cập bằng cách gộp quyền của mẫu với quyền của nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một.

Vì hệ thống không có trường Công ty trên mẫu và không có quy tắc lọc theo công ty, dữ liệu hiển thị không bị giới hạn bởi công ty đang chọn [?]. Các nút Generate Sample và unlink lines bị ẩn đối với nhóm này. Các chức năng chạy quyền hệ thống không được xác định [?].

Vai trò Người dùng dự án có quyền thực hiện các thao tác trên Kế hoạch thanh toán sản phẩm nhưng bị hạn chế xóa khi trạng thái đã xác nhận.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các dòng kế hoạch | Danh sách dòng con của chứng từ | Dòng kế hoạch sản lượng thanh toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/deliverable_payment_plan.md](../../_tech/du_an_thi_cong/deliverable_payment_plan.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
