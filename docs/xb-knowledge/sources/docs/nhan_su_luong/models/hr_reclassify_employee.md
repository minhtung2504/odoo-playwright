---
title: Điều chuyển
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.reclassify.employee
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Điều chuyển

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Điều chuyển dùng để quản lý việc thay đổi thông tin nhân viên như vị trí làm việc, cấp bậc và phòng ban.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nháp rồi Trình và Đã xác nhận hoặc Hết hiệu lực hoặc Huỷ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Confirmed cập nhật thông tin nhân viên và chuyển trạng thái sang Đã xác nhận. Nút Create Appendix tạo mới bản ghi phụ lục từ hợp đồng gần nhất. Nút Set to expired mở cửa sổ cập nhật ngày kết thúc. Nút Set to Draft đưa chứng từ về trạng thái Nháp. Nút Cancel hủy bỏ chứng từ.
- [Chặn chính](#quy-tắc-chặn): Hệ thống khóa các trường dữ liệu khi chứng từ không còn ở trạng thái Nháp.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tự động tạo Công việc dự án khi tạo Điều chuyển.

## Hỏi đáp nhanh

#### Điều chuyển: Làm thế nào để đưa chứng từ về trạng thái Nháp?
Cách hỏi khác: Cách đưa về bản nháp; Làm sao để đưa về Nháp
Hệ thống chuyển trạng thái chứng từ về Nháp khi người dùng nhấn nút Set to Draft. Điều kiện áp dụng là trạng thái hiện tại của chứng từ không thuộc Trình hoặc Huỷ.
Xem mục Đưa về bản nháp.

#### Điều chuyển: Tại sao không thể xóa chứng từ ở trạng thái Đã xác nhận?
Cách hỏi khác: Tại sao không xóa được; Lỗi không xóa được chứng từ
Hệ thống chỉ cho phép xóa chứng từ khi trạng thái là Nháp. Nếu thực hiện xóa ở các trạng thái khác, hệ thống sẽ báo lỗi: "You cannot delete decision which is not draft !".
Xem mục Xóa chứng từ.

#### Điều chuyển: Bấm nút Confirmed thì hệ thống làm gì?
Cách hỏi khác: Nút Confirmed có tác dụng gì; Chức năng của nút Confirmed
Hệ thống chuyển trạng thái chứng từ sang Đã xác nhận. Hệ thống thực hiện kiểm tra thay đổi, kiểm tra ngày hết hạn, cập nhật thông tin nhân viên, cập nhật lịch làm việc, xử lý điều chuyển đồng thời, cập nhật hợp đồng, gửi thông báo và tạo nhiệm vụ mới.
Xem mục Confirmed.

#### Điều chuyển: Bấm nút Create Appendix thì hệ thống làm gì?
Cách hỏi khác: Nút Create Appendix làm gì; Chức năng tạo phụ lục
Hệ thống sinh chứng từ phụ lục ở trạng thái Nháp. Hệ thống tìm kiếm hợp đồng gần nhất làm cơ sở, lấy các giá trị mặc định từ hợp đồng, cập nhật thông tin từ Điều chuyển, tính toán lương và xác định loại hợp đồng cho phụ lục.
Xem mục Create Appendix.

#### Điều chuyển: Tại sao không thể bấm nút Cancel khi có Ngày hết hạn và loại Đồng thời?
Cách hỏi khác: Lỗi khi bấm Cancel; Tại sao không hủy được
Hệ thống báo lỗi "Expired date is set. Unable to set as cancel." nếu chứng từ có Ngày hết hạn và thuộc loại Đồng thời.
Xem mục Cancel.

#### Điều chuyển: Bấm nút Set to Draft thì hệ thống làm gì?
Cách hỏi khác: Nút Set to Draft làm gì; Chức năng Set to Draft
Hệ thống cập nhật trạng thái của Điều chuyển thành Nháp. Điều kiện áp dụng là trạng thái hiện tại không thuộc Trình hoặc Huỷ.
Xem mục Set to Draft.

#### Điều chuyển: Bấm nút Set to expired thì hệ thống làm gì?
Cách hỏi khác: Nút Set to expired làm gì; Chức năng đặt trạng thái hết hạn
Hệ thống mở cửa sổ mới hiển thị giao diện Cập nhật ngày kết thúc. Điều kiện áp dụng là trạng thái của Điều chuyển phải là Đã xác nhận.
Xem mục Set to expired.

#### Điều chuyển: Các trường thông tin nào được phép chỉnh sửa khi chứng từ ở trạng thái Nháp?
Cách hỏi khác: Những trường nào có thể sửa khi ở trạng thái Nháp?; Cho phép sửa những gì khi đang ở trạng thái Nháp?
Người dùng chỉ có thể thêm mới hoặc chỉnh sửa dữ liệu khi chứng từ ở trạng thái Nháp.
Các trường bao gồm: Ngày quyết định, Ngày hiệu lực, Số quyết định, Loại điều chuyển, Công ty, Quyết định, Nơi làm việc mới, Lịch làm việc mới, Chế độ ngày phép năm mới, Phòng ban/Bộ phận mới, Chức danh mới, Cấp bậc mới, Nhóm lao động mới, Chức danh kiêm nhiệm mới, Người ký, Người ký được ủy quyền.
Xem mục Sửa và xóa theo trạng thái.

#### Điều chuyển: Hệ thống tính toán lương như thế nào khi tạo phụ lục?
Cách hỏi khác: Công thức tính lương cho phụ lục là gì?; Lương trong phụ lục tính thế nào?
Lương được tính toán dựa trên mức lương đề xuất và tỷ lệ lương thử việc (nếu có).
Ví dụ số liệu minh họa: Nếu mức lương đề xuất là 10.000.000 và tỷ lệ lương thử việc là 80%, hệ thống sẽ tính toán lương là 8.000.000.
Xem mục Create Appendix.

#### Điều chuyển: Các trường nào tự động lấy dữ liệu khi tạo phụ lục?
Cách hỏi khác: Phụ lục lấy dữ liệu từ đâu?; Các trường tự điền trong phụ lục là gì?
Phòng ban lấy từ Phòng ban mới, Công việc lấy từ Công việc mới, Cấp bậc lấy từ Cấp bậc mới, Ngày ký lấy từ Ngày bắt đầu, Lương tại ngày ký lấy từ Mức lương đề xuất, Lương lấy từ Mức lương đề xuất và Tỷ lệ lương thử việc, Tỷ lệ lương thử việc lấy từ Tỷ lệ lương thử việc, Các chế độ phúc lợi lấy từ Danh sách phúc lợi.
Xem mục Create Appendix.

#### Điều chuyển: Ai có quyền thực hiện các thao tác trên chứng từ?
Cách hỏi khác: Ai được phép bấm nút Confirmed?; Ai được quyền bấm nút Cancel?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng.

#### Điều chuyển: Báo cáo này lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu của báo cáo ĐƠN NGHỈ VIỆC là gì?; Báo cáo này lấy dữ liệu từ đâu?
Báo cáo lấy dữ liệu từ danh sách Điều chuyển gắn với nhân viên.
Xem mục 14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: Employees ‣ Reclassify Decision ‣ Onboard, Reclassify, Offboard hoặc Reward.

Danh mục cần khai báo trước:
- Nhân viên
- Lý do
- Loại điều chuyển
- Công ty
- Nơi làm việc
- Vị trí làm việc
- Lịch làm việc
- Nơi làm việc mới
- Vị trí làm việc mới
- Lịch làm việc mới
- Phòng ban/Bộ phận
- Chức danh
- Cấp bậc
- Nhóm lao động
- Phòng ban/Bộ phận mới
- Chức danh mới
- Cấp bậc mới
- Nhóm lao động mới
- Chức danh kiêm nhiệm mới
- Người ký
- Ứng viên

Tham số cần bật: chưa xác định [?]

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Trình -> Đã xác nhận / Hết hiệu lực / Huỷ

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Trình | Submit | - | Trạng thái khác Nháp |
| Nháp | Nháp | Set to Draft | - | Trạng thái không thuộc (Trình, Huỷ) |
| Trình | Nháp | Set to Draft | - | Trạng thái không thuộc (Trình, Huỷ) |
| Đã xác nhận | Hết hiệu lực | Set to expired | - | Là kiêm nhiệm là sai hoặc Trạng thái khác Đã xác nhận |
| Đã xác nhận | Huỷ | Cancel | - | Trạng thái khác Đã xác nhận |
| Nháp | Nháp | Confirmed | - | Trạng thái không thuộc (Nháp, Trình) |
| - | - | toogle | - | luôn |
| - | - | Apply | - | luôn |
| - | - | Create Appendix | - | Trạng thái không thuộc [Trình, Đã xác nhận] hoặc Loại khác reclassify |

> **Lưu ý:** Các trường thông tin cho cột Ai và các thay đổi trường dữ liệu khi bấm nút chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn menu Onboard, Reclassify, Offboard hoặc Reward.
2. Nhấn nút tạo mới để tạo chứng từ Điều chuyển.
3. Nhập các thông tin bắt buộc:
    - Ngày hiệu lực
    - Loại điều chuyển
4. Nhấn nút Apply để lưu thông tin.
Kết quả: Hệ thống tạo mới chứng từ với trạng thái Nháp.

### Xác nhận
1. Chọn chứng từ cần xử lý.
2. Nhấn nút Confirmed.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang Đã xác nhận.

### Hủy
1. Chọn chứng từ có trạng thái khác Đã xác nhận.
2. Nhấn nút Cancel.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang Huỷ.

### Đưa về bản nháp
1. Chọn chứng từ có trạng thái không thuộc Trình hoặc Huỷ.
2. Nhấn nút Set to Draft.
Kết quả: Hệ thống chuyển trạng thái chứng từ về Nháp.

### Đặt trạng thái hết hạn
1. Chọn chứng từ có trạng thái khác Đã xác nhận hoặc có trường Là kiêm nhiệm là sai.
2. Nhấn nút Set to expired.
Kết quả: Hệ thống cập nhật trạng thái chứng từ.

### Tạo phụ lục
1. Chọn chứng từ có trạng thái không thuộc Trình, Đã xác nhận hoặc có Loại khác reclassify.
2. Nhấn nút Create Appendix.
Kết quả: Hệ thống tạo phụ lục cho chứng từ.

### Gửi duyệt
1. Chọn chứng từ có trạng thái khác Nháp.
2. Nhấn nút Submit.
Kết quả: Hệ thống chuyển trạng thái chứng từ sang Trình.

### Bật/Tắt
1. Nhấn nút toogle.
Kết quả: Hệ thống thay đổi trạng thái bật/tắt của trường tương ứng.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xác nhận điều chuyển nhân viên (Confirmed)

Kịch bản này mô tả quá trình xác nhận một yêu cầu điều chuyển nhân viên từ trạng thái Nháp hoặc Trình sang Đã xác nhận.

Số liệu minh họa:
- Loại điều chuyển: onboard
- Ngày bắt đầu: 01/01/2024
- Bộ phận mới: Phòng Nhân sự
- Công việc mới: Chuyên viên tuyển dụng
- Cấp bậc mới: Cấp 2
- Vai trò mới: Nhân viên chính thức
- Địa chỉ mới: Quận 1, TP.HCM
- Địa điểm làm việc mới: Văn phòng chính
- Số ngày nghỉ phép năm: 12 ngày

Các bước thực hiện:
1. Người dùng tạo Điều chuyển với trạng thái Nháp.
2. Người dùng nhấn nút Confirmed.
3. Hệ thống kiểm tra các điều kiện:
   - Kiểm tra thay đổi: Vì có thay đổi dữ liệu nên hệ thống tiếp tục.
   - Kiểm tra ngày kết thúc: Vì là điều chuyển không đồng thời nên hệ thống tiếp tục.
4. Hệ thống cập nhật thông tin nhân viên từ dữ liệu mới:
   - Bộ phận: Phòng Nhân sự
   - Công việc: Chuyên viên tuyển dụng
   - Cấp bậc: Cấp 2
   - Vai trò: Nhân viên chính thức
   - Địa chỉ: Quận 1, TP.HCM
   - Địa điểm làm việc: Văn phòng chính
   - Số ngày nghỉ phép năm: 12 ngày
5. Hệ thống cập nhật lịch làm việc mới cho nhân viên (nếu có thay đổi).
6. Hệ thống chuyển trạng thái chứng từ sang Đã xác nhận.
7. Hệ thống gửi thông báo cho hợp đồng và cho chứng từ điều chuyển về việc cập nhật ngày kết thúc.
8. Hệ thống tìm kiếm các phân bổ vị trí công việc dựa trên Công việc mới và Bộ phận mới để tạo nhiệm vụ mới từ mẫu.

Kết quả:
- Trạng thái chứng từ chuyển sang Đã xác nhận.
- Bút toán Nợ/Có được ghi nhận theo cấu hình của hệ thống.
- Hệ thống tự động tạo Công việc dự án (loại công việc và trạng thái chưa xác định [?]).

### Kịch bản tạo phụ lục cho điều chuyển (Create Appendix)

Kịch bản này mô tả việc tạo mới bản ghi phụ lục dựa trên thông tin từ một Điều chuyển đang ở trạng thái Nháp.

Số liệu minh họa:
- Ngày bắt đầu: 01/01/2024
- Phòng ban mới: Phòng Kinh doanh
- Công việc mới: Nhân viên bán hàng
- Cấp bậc mới: Cấp 1
- Mức lương đề xuất: 10.000.000
- Tỷ lệ lương thử việc: 80%
- Danh sách phúc lợi: Bảo hiểm sức khỏe, Trợ cấp ăn trưa

Các bước thực hiện:
1. Người dùng tạo Điều chuyển ở trạng thái Nháp với loại điều chuyển khác loại reclassify.
2. Người dùng nhấn nút Create Appendix.
3. Hệ thống tìm kiếm hợp đồng gần nhất của nhân viên để làm cơ sở tạo phụ lục.
4. Hệ thống lấy các giá trị mặc định từ hợp đồng với ngày bắt đầu là ngày 01/01/2024.
5. Hệ thống cập nhật các thông tin từ Điều chuyển:
   - Phòng ban: Phòng Kinh doanh
   - Công việc: Nhân viên bán hàng
   - Cấp bậc: Cấp 1
   - Ngày ký: 01/01/2024
6. Hệ thống tính toán và cập nhật các thông tin:
   - Lương tại ngày ký: 10.000.000
   - Lương: 8.000.000 (tính từ 10.000.000 và tỷ lệ 80%)
   - Tỷ lệ lương thử việc: 80%
   - Các chế độ phúc lợi: Bảo hiểm sức khỏe, Trợ cấp ăn trưa
7. Hệ thống xác định loại hợp đồng cho phụ lục dựa trên loại hợp đồng thử việc hoặc loại hợp đồng của ứng viên.
8. Hệ thống tạo mới bản ghi phụ lục và mở giao diện biểu mẫu của phụ lục.

Kết quả:
- Sinh chứng từ phụ lục ở trạng thái Nháp.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (42 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhân viên | Employee | Chọn nhân viên áp dụng quyết định. | Tùy chỉnh Xboss |
| Ngày quyết định | Decision date | Ngày ban hành quyết định. | Tùy chỉnh Xboss |
| Ngày hiệu lực | Effective date | Ngày bắt đầu có hiệu lực. | Tùy chỉnh Xboss |
| Ngày kết thúc | Expired date | Ngày kết thúc hiệu lực. | Tùy chỉnh Xboss |
| Lý do | Reason | Chọn lý do thực hiện quyết định. | Tùy chỉnh Xboss |
| Ghi chú | Note | Nhập nội dung ghi chú bổ sung. | Tùy chỉnh Xboss |
| Số quyết định | Decision Number | Nhập số hiệu quyết định. | Tùy chỉnh Xboss |
| Loại điều chuyển | Reclassify Type | Chọn loại điều chuyển nhân sự. | Tùy chỉnh Xboss |
| Loại | Reclassify Type Option | Chọn loại hình điều chuyển. | Tùy chỉnh Xboss |
| Adjustment | Adjustment | Nhập nội dung điều chỉnh. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý. | Tùy chỉnh Xboss |
| Là kiêm nhiệm | Is Concurrent | Xác định nhân viên có làm kiêm nhiệm. | Tùy chỉnh Xboss |
| Quyết định | Decision Name | Tên quyết định điều chuyển. | Tùy chỉnh Xboss |
| Nhãn thông tin | Label Widget | Hiển thị nhãn thông tin tóm tắt. | Tùy chỉnh Xboss |
| Trạng thái | State | Trạng thái của quyết định. | Tùy chỉnh Xboss |
| Loại | Mode | Chọn loại hình quyết định. | Tùy chỉnh Xboss |
| Hết hiệu lực | Expired | Xác định quyết định đã hết hiệu lực. | Tùy chỉnh Xboss |
| Nơi làm việc | Work Address | Nơi làm việc hiện tại của nhân viên. | Tùy chỉnh Xboss |
| Vị trí làm việc | Work Location | Vị trí làm việc hiện tại. | Tùy chỉnh Xboss |
| Lịch làm việc | Working Hours | Lịch làm việc hiện tại. | Tùy chỉnh Xboss |
| Chế độ ngày phép năm | Annual Leave Days | Số ngày phép năm hiện tại. | Tùy chỉnh Xboss |
| Nơi làm việc mới | New Work Address | Nơi làm việc mới của nhân viên. | Tùy chỉnh Xboss |
| Vị trí làm việc mới | New Work Location | Vị trí làm việc mới. | Tùy chỉnh Xboss |
| Lịch làm việc mới | New Working Hours | Lịch âm việc mới. | Tùy chỉnh Xboss |
| Chế độ ngày phép năm mới | New Annual Leave Days | Số ngày phép năm mới. | Tùy chỉnh Xboss |
| Phòng ban/Bộ phận | Department | Phòng ban hiện tại của nhân viên. | Tùy chỉnh Xboss |
| Chức danh | Job Position | Chức danh hiện tại của nhân viên. | Tùy chỉnh Xboss |
| Cấp bậc | Job Level | Cấp bậc hiện tại của nhân viên. | Tùy chỉnh Xboss |
| Nhóm lao động | Headcount Type | Nhóm lao động hiện tại. | Tùy chỉnh Xboss |
| Chức danh kiêm nhiệm | Sub Jobs | Danh sách chức danh kiêm nhiệm. | Tùy chỉnh Xboss |
| Phòng ban/Bộ phận mới | New Department | Phòng ban mới của nhân viên. | Tùy chỉnh Xboss |
| Chức danh mới | New Job | Chức danh mới của nhân viên. | Tùy chỉnh Xboss |
| Cấp bậc mới | New Level | Cấp bậc mới của nhân viên. | Tùy chỉnh Xboss |
| Nhóm lao động mới | New Headcount Type | Nhóm lao động mới. | Tùy chỉnh Xboss |
| Chức danh kiêm nhiệm mới | New Sub Job | Chức danh kiêm nhiệm mới. | Tùy chỉnh Xboss |
| Người ký | Signer | Chọn người ký duyệt quyết định. | Tùy chỉnh Xboss |
| Người ký được ủy quyền | Authorized Signatory | Xác định việc ký thay hoặc ký ủy quyền. | Tùy chỉnh Xboss |
| Hiển thị thông tin công việc | Show Job Info | Hiển thị thông tin công việc. | Tùy chỉnh Xboss |
| Tệp đính kèm | Attachments | Đính kèm tài liệu liên quan. | Tùy chỉnh Xboss |
| Loại hồ sơ | Employee Option | Chọn loại hồ sơ nhân sự. | Tùy chỉnh Xboss |
| Loại hồ sơ mới | New Employee Option | Chọn loại hồ sơ mới. | Tùy chỉnh Xboss |
| Ứng viên | Applicant | Chọn ứng viên cho hồ sơ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhân viên | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi theo điều kiện trên màn hình |
| Ngày quyết định | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Ngày hiệu lực | Người dùng nhập | - | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Ngày kết thúc | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Khóa khi luôn khóa trên một số màn hình |
| Lý do | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| Số quyết định | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Loại điều chuyển | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Khóa khi Trạng thái khác Nháp |
| Loại | Tự lấy | lấy từ Loại điều chuyển | - | Luôn sửa được |
| Adjustment | Tự tính | tự tính | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Nháp |
| Là kiêm nhiệm | Tự lấy | lấy từ Loại điều chuyển | - | Luôn sửa được |
| Quyết định | Tự tính | tự tính từ Loại điều chuyển, Nhân viên (có lưu) | - | Khóa khi Trạng thái khác Nháp hoặc luôn khóa trên một số màn hình |
| Nhãn thông tin | Tự tính | tự tính từ Là kiêm nhiệm, Chức danh mới, Ngày hiệu lực, Loại điều chuyển | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | mặc định Nháp | - | Luôn sửa được |
| Loại | Người dùng nhập | mặc định Chính; điền khi đổi Loại điều chuyển | - | Luôn sửa được |
| Hết hiệu lực | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Nơi làm việc | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi luôn khóa trên một số màn hình |
| Vị trí làm việc | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Lịch làm việc | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi luôn khóa trên một số màn hình |
| Chế độ ngày phép năm | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi luôn khóa trên một số màn hình |
| Nơi làm việc mới | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi Trạng thái khác Nháp |
| Vị trí làm việc mới | Người dùng nhập | - | - | Luôn sửa được |
| Lịch làm việc mới | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi Trạng thái khác Nháp |
| Chế độ ngày phép năm mới | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi Trạng thái khác Nháp |
| Phòng ban/Bộ phận | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi luôn khóa trên một số màn hình |
| Chức danh | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi luôn khóa trên một số màn hình |
| Cấp bậc | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi luôn khóa trên một số màn hình |
| Nhóm lao động | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi luôn khóa trên một số màn hình |
| Chức danh kiêm nhiệm | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Phòng ban/Bộ phận mới | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi Trạng thái khác Nháp |
| Chức danh mới | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi Trạng thái khác Nháp và Là kiêm nhiệm là sai |
| Cấp bậc mới | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi Trạng thái khác Nháp |
| Nhóm lao động mới | Người dùng nhập | điền khi đổi Nhân viên, Default employee id, Reclassify default new datas | - | Khóa khi Trạng thái khác Nháp |
| Chức danh kiêm nhiệm mới | Người dùng nhập | - | Khi Là kiêm nhiệm là đúng | Khóa khi Trạng thái khác Nháp |
| Người ký | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Người ký được ủy quyền | Người dùng nhập | - | - | Khóa khi Trạng thái khác Nháp |
| Hiển thị thông tin công việc | Tự lấy | lấy từ Loại điều chuyển | - | Luôn sửa được |
| Tệp đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Loại hồ sơ | Người dùng nhập | điền khi đổi Nhân viên, Ngày kết thúc | - | Luôn sửa được |
| Loại hồ sơ mới | Người dùng nhập | điền khi đổi Nhân viên, Ngày kết thúc | - | Luôn sửa được |
| Ứng viên | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Chứng từ đang trong quá trình soạn thảo. |
| Trình | Chứng từ đang chờ phê duyệt. |
| Đã xác nhận | Chứng từ đã được phê duyệt. |
| Hết hiệu lực | Chứng từ đã hết thời hạn sử dụng. |
| Huỷ | Chứng từ đã bị hủy bỏ. |

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chính | - |
| Kiêm nhiệm | - |

## Giá trị tự động điền

Lúc tạo mới:
- Số quyết định: mặc định tính lúc tạo mới [Code]
- Công ty: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định Nháp
- Loại: mặc định Chính; điền khi đổi Loại điều chuyển
- Hết hiệu lực: mặc định False
- Loại điều chuyển: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại điều chuyển: hệ thống điền Loại
- Khi đổi Nhân viên, Default employee id, Reclassify default new datas: hệ thống điền Nơi làm việc mới, Chế độ ngày phép năm mới, Nơi làm việc, Chế độ ngày phép năm, Phòng ban/Bộ phận, Cấp bậc, Nhóm lao động, Chức danh, Lịch làm việc, Phòng ban/Bộ phận mới, Cấp bậc mới, Nhóm lao động mới, Chức danh mới, Lịch làm việc mới
- Khi đổi Nhân viên, Ngày kết thúc: hệ thống điền Loại hồ sơ, Loại hồ sơ mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Quyết định

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirmed | ẩn khi Trạng thái không thuộc (Nháp, Trình) | - | Tùy chỉnh Xboss | có |
| Submit | ẩn khi Trạng thái khác Nháp | - | Tùy chỉnh Xboss | có |
| Set to expired | ẩn khi Là kiêm nhiệm là sai hoặc Trạng thái khác Đã xác nhận | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Trạng thái không thuộc (Trình, Huỷ) | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái khác Đã xác nhận | - | Tùy chỉnh Xboss | có |
| toogle | luôn hiện | - | - | có |
| Apply | luôn hiện | - | Tùy chỉnh Xboss | có |
| Create Appendix | ẩn khi Trạng thái không thuộc [Trình, Đã xác nhận] hoặc Loại khác reclassify | - | Tùy chỉnh Xboss | có |

#### Confirmed
- Kích hoạt: nút Confirmed trên Điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Nháp, Trình).
- Các bước xử lý:
  1. Kiểm tra thay đổi: Nếu không có thay đổi nào được ghi nhận và loại điều chuyển thuộc loại 'reclassify', hệ thống báo "Decided not to change reclassify."
  2. Kiểm tra ngày hết hạn: Nếu có ngày kết thúc và không phải là điều chuyển đồng thời, hệ thống báo "Expired date is set. Can't set to confirm."
  3. Cập nhật thông tin nhân viên: Nếu là điều chuyển không đồng thời và loại điều chuyển thuộc loại 'onboard' hoặc 'reclassify', hệ thống cập nhật các trường: Bộ phận, Công việc, Cấp bậc, Vai trò, Địa chỉ, Địa điểm làm việc, Số ngày nghỉ phép năm từ dữ liệu mới.
  4. Cập nhật lịch làm việc: Nếu lịch làm việc thay đổi, hệ thống cập nhật lịch làm việc mới cho nhân viên.
  5. Xử lý điều chuyển đồng thời: Nếu là điều chuyển đồng thời và có ngày kết thúc trước ngày hiện tại, hệ thống đánh dấu trạng thái hết hạn cho nhân viên.
  6. Chuyển trạng thái: Hệ thống chuyển trạng thái chứng từ sang Đã xác nhận.
  7. Cập nhật hợp đồng: Nếu là điều chuyển loại 'offboard' và có ngày hiệu lực, hệ thống lấy hợp đồng mở gần nhất của nhân viên và cập nhật ngày kết thúc là ngày trước ngày hiệu lực.
  8. Thông báo hợp đồng: Hệ thống gửi thông báo cho hợp đồng về việc cập nhật ngày kết thúc.
  9. Thông báo điều chuyển: Hệ thống gửi thông báo cho chứng từ về việc cập nhật ngày kết thúc hợp đồng.
  10. Tạo nhiệm vụ: Hệ thống tìm kiếm các phân bổ vị trí công việc dựa trên công việc mới và bộ phận mới. Nếu có mẫu nhiệm vụ, hệ thống tự động tạo nhiệm vụ mới từ mẫu đó.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành Đã xác nhận; bút toán Nợ/Có theo cấu hình
- Tác động phụ:
    - Gửi thông báo cho hợp đồng.
    - Gửi thông báo cho điều chuyển.
    - Tạo nhiệm vụ mới.
- Hoàn tác: không hoàn tác được

#### Create Appendix
- Kích hoạt: nút Create Appendix trên Điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc [Trình, Đã xác nhận] hoặc Loại khác reclassify. Thiếu thì hệ thống báo "A valid contract could not be found as the basis for the appendix."
- Các bước xử lý:
  1. Hệ thống tìm kiếm hợp đồng gần nhất của nhân viên để làm cơ sở tạo phụ lục.
  2. Hệ thống lấy các giá trị mặc định từ hợp đồng với ngày bắt đầu là ngày có hiệu lực của Điều chuyển.
  3. Hệ thống cập nhật các thông tin sau từ Điều chuyển:
     - Phòng ban
     - Công việc
     - Cấp bậc
     - Ngày ký
  4. Hệ thống tính toán và cập nhật các thông tin sau:
     - Lương tại ngày ký: lấy từ mức lương đề xuất của ứng viên
     - Lương: tính toán dựa trên mức lương đề xuất và tỷ lệ lương thử việc (nếu có)
     - Tỷ lệ lương thử việc
     - Các chế độ phúc lợi: lấy từ danh sách phúc lợi của ứng viên
  5. Hệ thống xác định loại hợp đồng cho phụ lục dựa trên loại hợp đồng thử việc hoặc loại hợp đồng của ứng viên.
  6. Hệ thống tạo mới bản ghi phụ lục và mở giao diện biểu mẫu của phụ lục.
- Dữ liệu tự lấy:
  - Phòng ban lấy từ Phòng ban mới
  - Công việc lấy từ Công việc mới
  - Cấp bậc lấy từ Cấp bậc mới
  - Ngày ký lấy từ Ngày bắt đầu
  - Lương tại ngày ký lấy từ Mức lương đề xuất
  - Lương lấy từ Mức lương đề xuất và Tỷ lệ lương thử việc
  - Tỷ lệ lương thử việc lấy từ Tỷ lệ lương thử việc
  - Các chế độ phúc lợi lấy từ Danh sách phúc lợi
- Kết quả: sinh chứng từ phụ lục ở trạng thái Nháp; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set to expired
- Kích hoạt: nút Set to expired trên Điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Đã xác nhận. Thiếu thì hệ thống báo "State must be confirmed. Unable to set as expired."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Điều chuyển
  2. Hệ thống mở cửa sổ mới hiển thị giao diện Cập nhật ngày kết thúc
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (Trình, Huỷ). Thiếu thì hệ thống báo "Can't set the effective reclassification to draft"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái hiện tại của Điều chuyển
  2. Hệ thống cập nhật trạng thái của Điều chuyển thành Nháp
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Nháp; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Đã xác nhận. Nếu có Ngày hết hạn và là loại Đồng thời, hệ thống báo "Expired date is set. Unable to set as cancel."
- Các bước xử lý:
  1. Kiểm tra nếu có Ngày hết hạn và là loại Đồng thời thì dừng xử lý và báo lỗi.
  2. Nếu không phải loại Đồng thời và có thông tin cập nhật nhân viên (trong trường hợp loại là Nhận việc hoặc Phân loại lại), hệ thống cập nhật các trường: Phòng ban, Công việc, Cấp bậc, Vai trò, Địa chỉ, Địa điểm làm việc, Số ngày nghỉ phép năm từ các trường hiện tại của Điều chuyển.
  3. Nếu có sự thay đổi về Lịch làm việc, hệ thống cập nhật Lịch làm việc mới.
  4. Hệ thống cập nhật trạng thái thành Huỷ, đặt trường Đã hết hạn thành False và xóa Ngày hết hạn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Huỷ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: cập nhật thông tin nhân viên liên quan
- Hoàn tác: không hoàn tác được

#### Submit
- Kích hoạt: nút Submit trên Điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác Nháp.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Trình.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái đổi thành Trình; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Apply
- Kích hoạt: nút Apply trên Điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành Hết hiệu lực
  2. Hệ thống cập nhật trường Đã hết hiệu lực thành True
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Hết hiệu lực; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Nháp. Thiếu thì hệ thống báo "You cannot delete decision which is not draft !"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Điều chuyển.
  2. Nếu trạng thái không phải là Nháp, hệ thống dừng xử lý và báo lỗi.
  3. Nếu trạng thái là Nháp, hệ thống thực hiện xóa bản ghi.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: xóa bản ghi Điều chuyển; không có chứng từ nào được sinh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ngày hiệu lực, Ngày kết thúc | "%s "Expired date" must be greater than "Effective date"." | [?] |
| Bấm nút Confirmed | "Decided not to change reclassify." | [?] |
| Bấm nút Confirmed | "Expired date is set. Can't set to confirm." | [?] |
| Bấm nút Set to expired | "State must be confirmed. Unable to set as expired." | [?] |
| Bấm nút Set to Draft | "Can't set the effective reclassification to draft" | [?] |
| Bấm nút Cancel | "Expired date is set. Unable to set as cancel." | [?] |
| Bấm nút Create Appendix | "A valid contract could not be found as the basis for the appendix." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái Nháp | Trạng thái Trình | Trạng thái Đã xác nhận | Trạng thái Hết hiệu lực | Trạng thái Huỷ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nhân viên | Khóa khi theo điều kiện trên màn hình [?] | Khóa | Khóa | Khóa | Khóa |
| Ngày quyết định | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Ngày hiệu lực | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Ngày kết thúc | Khóa | Khóa | Khóa | Khóa | Khóa |
| Số quyết định | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Loại điều chuyển | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Công ty | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Quyết định | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Nơi làm việc | Khóa | Khóa | Khóa | Khóa | Khóa |
| Vị trí làm việc | Khóa | Khóa | Khóa | Khóa | Khóa |
| Lịch làm việc | Khóa | Khóa | Khóa | Khóa | Khóa |
| Chế độ ngày phép năm | Khóa | Khóa | Khóa | Khóa | Khóa |
| Nơi làm việc mới | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Lịch làm việc mới | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Chế độ ngày phép năm mới | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Phòng ban/Bộ phận | Khóa | Khóa | Khóa | Khóa | Khóa |
| Chức danh | Khóa | Khóa | Khóa | Khóa | Khóa |
| Cấp bậc | Khóa | Khóa | Khóa | Khóa | Khóa |
| Nhóm lao động | Khóa | Khóa | Khóa | Khóa | Khóa |
| Chức danh kiêm nhiệm | Khóa | Khóa | Khóa | Khóa | Khóa |
| Phòng ban/Bộ phận mới | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Chức danh mới | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Cấp bậc mới | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Nhóm lao động mới | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Chức danh kiêm nhiệm mới | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Người ký | Cho phép | Khóa | Khóa | Khóa | Khóa |
| Người ký được ủy quyền | Cho phép | Khóa | Khóa | Khóa | Khóa |

Chi tiết thêm/xóa:
Người dùng chỉ có thể thêm mới hoặc chỉnh sửa dữ liệu khi chứng từ ở trạng thái Nháp.

Xóa chứng từ:
Hệ thống chỉ cho phép xóa chứng từ khi trạng thái là Nháp. Nếu thực hiện xóa ở các trạng thái khác, hệ thống báo lỗi: "You cannot delete decision which is not draft !".

> **Lưu ý:** Hệ thống kiểm tra điều kiện ngày kết thúc phải lớn hơn ngày hiệu lực.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động sau cho chứng từ Điều chuyển:

Cập nhật hành động hết hạn
Hệ thống quét các bản ghi có trạng thái Xác nhận, chế độ Đồng thời và có Ngày kết thúc nhỏ hơn hoặc bằng ngày hiện tại. Hệ thống thực hiện hành động cho các bản ghi này.
- Tần suất: 1 ngày.
- Trạng thái kích hoạt: theo cấu hình khi cài [?].
- Bản ghi bị tác động: Bản ghi có trạng thái Xác nhận, chế độ Đồng thời và Ngày kết thúc nhỏ hơn hoặc bằng ngày hiện tại.

Chạy xác nhận
Hệ thống tìm các bản ghi có trạng thái Đã gửi và Ngày có hiệu lực nhỏ hơn hoặc bằng ngày hiện tại. Hệ thống thực hiện hành động chuyển sang Xác nhận cho các bản ghi này.
- Tần suất: 1 ngày.
- Trạng thái kích hoạt: theo cấu hình khi cài [?].
- Bản ghi bị tác động: Bản ghi có trạng thái Đã gửi và Ngày có hiệu lực nhỏ hơn hoặc bằng ngày hiện tại.

Hành động bổ sung
Hệ thống hỗ trợ hành động in báo cáo định dạng DOCX.
- Điều kiện kích hoạt: Không có.
- Bản ghi bị tác động: Bản ghi được chọn.
- Người nhận: Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi tạo Điều chuyển, hệ thống tự động tạo Công việc dự án.

Chưa xác định [?] loại công việc dự án được tạo ra là gì.
Chưa xác định [?] trạng thái của công việc dự án sau khi tạo.
Chưa xác định [?] các bút toán kế toán hoặc phiếu kho phát sinh kèm theo.

## Báo cáo liên quan

Mức tin cậy: [UI]

### 14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC

Vị trí mở báo cáo
Người dùng mở báo cáo từ danh sách Điều chuyển tại mục Nhân sự.

Quyền xem báo cáo
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ danh sách Điều chuyển gắn với nhân viên.

Định dạng và khổ giấy
Chưa xác định [?].

In nhiều bản ghi
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| reclassify manager | có | có | có | có |
| reclassify user | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý và Người dùng đều có quyền Xem, Tạo, Sửa và Xóa đối với dữ liệu nhân viên. Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu của công ty đang chọn hoặc dữ liệu không thuộc về công ty nào. Vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty, người dùng chỉ thấy dữ liệu thuộc phạm vi công ty của mình. Các trường, nút và menu không bị ẩn theo nhóm [?]. Một số chức năng như In báo cáo trộn thư, Tạo phụ lục và Tạo nhiệm vụ được thực hiện vượt phân quyền. Vai trò cụ thể của từng nhóm chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-H-003 | Hệ thống sử dụng quyền hệ thống để truy cập mẫu báo cáo khi thực hiện hành động in báo cáo tổng hợp. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_reclassify_employee.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hệ thống cần truy cập dữ liệu cấu hình mẫu báo cáo trước khi thực hiện kiểm tra quyền sở hữu. |
| HT-H-004 | Hệ thống sử dụng quyền hệ thống để lấy hợp đồng gần nhất của nhân viên nhằm đảm bảo việc lấy dữ liệu hợp đồng cũ không bị chặn bởi quyền truy cập của người dùng. | Việc sử dụng quyền hệ thống tại đây là cần thiết để truy cập dữ liệu hợp đồng, tránh việc hệ thống báo lỗi khi người dùng không có quyền xem hợp tiếp hợp đồng cũ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/HCM/hr_reclassify_employee.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để xử lý nghiệp vụ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_reclassify_employee.md](../../_tech/HCM/hr_reclassify_employee.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
