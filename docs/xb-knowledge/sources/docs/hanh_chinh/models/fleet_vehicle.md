---
title: Phương tiện
linh_vuc: -
loai: chung_tu
model: fleet.vehicle
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Phương tiện

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý phương tiện
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập về, Đang thực hiện, Đã hết hạn hoặc Đã chốt
- [Trường và công thức chính](#công-thức-tính): Số lượng booking, Có sẵn, Tên, Tổng các hợp đồng đến hạn hoặc quá hạn trừ một
- [Nút chính](#nút-bấm-và-chức-năng): Xem đặt chỗ xe, Apply New Driver, Nhập về, Nhật ký phân bổ, Xem thông tin tài xế
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Nhập nhật ký công tơ mét, Lịch sử tài xế

## Hỏi đáp nhanh

#### Phương tiện: Làm thế nào để gán nhân viên quản lý cho Phương tiện?
Cách hỏi khác: Cách gán nhân viên quản lý cho xe?; Làm sao để chọn nhân viên quản lý cho Phương tiện?
Chọn Phương tiện chưa có Tài xế (Nhân viên), nhấn nút Chọn nhân viên, chọn nhân viên phù hợp và nhấn Lưu.
Xem mục Hướng dẫn thao tác.

#### Phương tiện: Làm thế nào để xem lịch sử và đặt chỗ của Phương tiện?
Cách hỏi khác: Xem nhật ký điều động và đặt chỗ ở đâu?; Cách xem lịch sử xe?
Nhấn nút Xem nhật ký điều động để xem nhật ký điều động và nhấn nút Xem đặt chỗ để xem các đặt chỗ.
Xem mục Hướng dẫn thao tác.

#### Phương tiện: Tại sao không thể xem thông tin tài xế?
Cách hỏi khác: Tại sao không xem được thông tin tài xế?; Lỗi không xem được thông tin tài xế?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng.

#### Phương tiện: Làm thế nào để đưa Phương tiện về trạng thái mở?
Cách hỏi khác: Cách đưa xe về trạng thái mở?; Làm sao để mở lại trạng thái Phương tiện?
Nhấn nút Quay lại trạng thái mở để đưa phương tiện về trạng trạng thái mở.
Xem mục Các bước chính của chức năng.

#### Phương tiện: Làm thế nào để gán Tài xế cho Phương tiện?
Cách hỏi khác: Cách gán tài xế cho xe?; Làm sao để gán tài xế?
Chọn Phương tiện cần thiết lập, nhấn nút Apply New Driver, chọn Tài xế từ danh sách hoặc chọn từ danh sách Future Driver và nhấn Lưu.
Xem mục Hướng dẫn thao tác.

#### Phương tiện: Số lượng booking được tính như thế nào?
Cách hỏi khác: Cách tính số lượng đặt chỗ; Công thức tính số lượng booking
Xem mục Công thức tính.
Số lượng booking là tổng số bản ghi đặt chỗ của phương tiện có thời điểm dừng lớn hơn hoặc bằng thời điểm hiện tại.
Công thức: Số lượng booking = Tổng số bản ghi có `stop_datetime` >= hiện tại và thuộc về phương tiện này.
Nếu không có bản ghi nào thỏa mãn điều kiện, giá trị là 0.

#### Tên phương tiện hiển thị như thế nào?
Cách hỏi khác: Tên hiển thị của xe gồm những gì?; Cách đặt tên phương tiện
Xem mục Công thức tính.
Tên của phương tiện được hiển thị theo định dạng kết hợp giữa Biển số xe và Tên tài xế.
Công thức: Tên = Biển số xe / (Tên tài xế hoặc 'Không có tài xế').
Nếu không có Biển số xe, hệ thống hiển thị 'No Plate'. Nếu không có tài xế, hệ thống hiển thị 'No Driver'.

#### Phương tiện: Tổng các hợp đồng đến hạn hoặc quá hạn trừ một tính như thế nào?
Cách hỏi khác: Cách tính thông báo hợp đồng; Công thức tính hợp đồng quá hạn
Xem mục Công thức tính.
Số lượng này dùng để hiển thị thông báo về các hợp đồng cần gia hạn.
Công thức: Tổng các hợp đồng đến hạn hoặc quá hạn trừ một = (Tổng số hợp đồng có trạng thái 'mở' hoặc 'hết hạn' và có ngày hết hạn mà ngày hết hạn nhỏ hơn ngày hiện tại hoặc nằm trong khoảng thời gian cảnh báo) - 1.
Nếu tổng số hợp đồng thỏa mãn điều kiện là 0, kết quả hiển thị sẽ là -1.

#### Phương tiện: Ai có quyền xem thông tin tài xế?
Cách hỏi khác: Ai được xem thông tin tài xế?; Phân quyền xem tài xế
Xem mục Nút bấm và chức năng.
Người dùng cần có quyền Officer: Manage all employees.
Điều kiện trước là phương tiện không có Tài xế (Nhân viên).

#### Phương tiện: Hệ thống tự động ghi nhận gì khi gán tài xế?
Cách hỏi khác: Gán tài xế có tự động tạo gì không?; Liên kết phân hệ khác
Xem mục Liên kết phân hệ khác.
Hệ thống tự động tạo lịch sử tài xế khi có hành động liên quan đến việc gán tài xế cho xe.
Hệ thống tự động tạo và ghi nhận các dữ liệu liên quan đến quản lý phương tiện như Nhật ký công tơ mét cho từng xe.

#### Phương tiện: Nút Apply New Driver lấy dữ liệu từ đâu?
Cách hỏi khác: Nút Apply New Driver lấy dữ liệu từ đâu?; Dữ liệu tự lấy của Apply New Driver
Xem mục Nút bấm và chức năng.
Dữ liệu tự lấy là Future Driver và Tài xế lấy từ Phương tiện.
Hệ thống thực hiện các bước như tìm Phương tiện cùng loại, xóa Tài xế cũ, đóng lịch sử và cập nhật Tài xế mới từ danh sách Future Driver.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Fleet ‣ Fleet ‣ Fleet.

Các danh mục cần khai báo trước:
- Fleet Manager
- Công ty
- Tiền tệ
- Tài xế
- Future Driver
- Mô hình
- Nhãn hiệu
- Trạng thái
- Danh mục
- Tài xế (Nhân viên)
- Tài xế tương lai (Nhân viên)

Cách cấp số chứng từ: không có.

## Quy trình

Nhập về -> Đang thực hiện -> Đã hết hạn / Đã chốt

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nhập về | Đang thực hiện | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang thực hiện | Đã hết hạn | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang thực hiện | Đã chốt | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

### Các bước chính của chức năng

1. Gán tài xế dự phòng: Nhấn nút Apply New Driver khi hệ thống không có Future Driver. Hành động này cập nhật trường Future Driver và Tài xế.
2. Xem nhật ký điều động: Nhấn nút Xem nhật ký điều động để xem lịch sử.
3. Quay lại trạng thái mở: Nhấn nút Quay lại trạng thái mở để đưa phương tiện về trạng thái mở.
4. Mở nhân viên: Nhấn nút Mở nhân viên khi hệ thống không có Tài xế (Nhân viên). Nút này yêu cầu quyền Officer: Manage all employees.
5. Xem đặt chỗ: Nhấn nút Xem đặt chỗ để xem danh sách đặt chỗ.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Phương tiện

1. Truy cập menu Fleet.
2. Chọn chức năng tạo mới Phương tiện.
3. Nhập các thông tin bắt buộc:
   - Mô hình
   - Đơn vị công tơ mét
4. Nhấn Lưu.

Kết quả: Hệ thống tạo mới bản ghi Phương tiện với các thông tin đã nhập.

### Gán Tài xế cho Phương tiện

1. Chọn Phương tiện cần thiết lập.
2. Nhấn nút Apply New Driver.
3. Chọn Tài xế từ danh sách hoặc chọn từ danh sách Future Driver.
4. Nhấn Lưu.

Kết quả: Hệ thống cập nhật thông tin Tài xế cho Phương tiện.

### Xem lịch sử và đặt chỗ

1. Nhấn nút Xem nhật ký điều động để xem nhật ký điều động.
2. Nhấn nút Xem đặt chỗ để xem các đặt chỗ.

Kết quả: Hệ thống hiển thị danh sách nhật ký và đặt chỗ liên quan đến Phương tiện.

### Gán nhân viên quản lý

1. Chọn Phương tiện chưa có Tài xế (Nhân viên).
2. Nhấn nút Chọn nhân viên.
3. Chọn nhân viên phù hợp.
4. Nhấn Lưu.

Kết quả: Hệ thống cập nhật nhân viên quản lý cho Phương tiện.

### Điều hướng và quay lại

1. Nhấn nút Quay lại để quay lại màn hình trước đó.
2. Nhấn nút Xem nhật ký điều động để xem nhật ký điều động.

Kết quả: Hệ thống chuyển hướng người dùng đến màn hình tương ứng.

## Kịch bản minh họa

Kịch bản này mô tả việc cập nhật tài xế cho phương tiện khi hệ thống không có dữ liệu tại trường Tài xế tương lai.

Số liệu minh họa:
- Phương tiện hiện tại: Xe máy.
- Tài xế hiện tại: Không có tài xế.
- Tài xế tương lai: Nguyễn Văn A.

Các bước thực hiện:
1. Người dùng chọn Phương tiện và nhấn nút Apply New Driver.
2. Hệ thống tìm các Phương tiện cùng loại với Phương tiện hiện tại mà có Tài xế thuộc danh sách Tài xế tương lai.
3. Hệ thống xóa Tài xế của các Phương tiện tìm được.
4. Hệ thống đóng lịch sử của các Phương tiện tìm được với ngày hiện tại.
5. Đối với Phương tiện hiện tại, hệ thống cập nhật trường kế hoạch thay đổi xe máy của Tài xế tương lai thành False.
6. Hệ thống cập nhật Tài xế của Phương tiện hiện tại bằng Tài xế tương lai.
7. Hệ thống xóa dữ liệu ở trường Tài xế tương lai của Phương tiện hiện tại.

Kết quả:
- Trường Tài xế và Tài xế tương lai thay đổi giá trị.
- Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Trạng thái hệ thống:
- Hệ thống tự động cập nhật lịch sử tài xế của một xe khi có hành động gán tài xế cho xe.
- Hệ thống thực hiện ghi nhận dữ liệu nhật ký công tơ mét cho từng xe khi có hành động cập nhật công tơ mét.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (66 trường); 4 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên xe | Chuẩn Odoo |
| Vehicle Description | Vehicle Description | Mô tả chi tiết về xe | Chuẩn Odoo |
| Đang hoạt động | Active | Trạng thái hoạt động của hồ sơ | Chuẩn Odoo |
| Fleet Manager | Fleet Manager | Người quản lý đội xe | Chuẩn Odoo |
| Công ty | Company | Công ty quản lý xe | Chuẩn Odoo |
| Tiền tệ | Currency Id | Đơn vị tiền tệ sử dụng | Chuẩn Odoo |
| Mã Quốc gia | Country Code | - | Chuẩn Odoo |
| Biển số xe | License Plate | Số đăng ký biển số xe | Chuẩn Odoo |
| Số khung | Chassis Number | Số khung máy của xe | Chuẩn Odoo |
| Đầu móc rơ-mooc | Trailer Hitch | Xác định xe có đầu móc rơ-mooc | Chuẩn Odoo |
| Tài xế | Driver | Tài xế hiện tại của xe | Chuẩn Odoo |
| Future Driver | Future Driver | Tài xế dự kiến tiếp theo | Chuẩn Odoo |
| Mô hình | Model | Mẫu xe định danh | Chuẩn Odoo |
| Nhãn hiệu | Brand | Nhãn hiệu sản xuất | Chuẩn Odoo |
| Assignment Logs | Assignment Logs | Lịch sử phân công tài xế | Chuẩn Odoo |
| Số lượng hợp đồng | Contract Count | Tổng số lượng hợp đồng | Chuẩn Odoo |
| Dịch vụ | Services | Tổng số lượt dịch vụ | Chuẩn Odoo |
| Chỉ số công tơ mét | Odometer | Tổng số lần đo công tơ mét | Chuẩn Odoo |
| Drivers History Count | Drivers History Count | Tổng số bản ghi lịch sử | Chuẩn Odoo |
| Ngày phân công | Assignment Date | Ngày xe sẵn sàng cho lần phân công tới | Chuẩn Odoo |
| Ngày đặt hàng | Order Date | Ngày đặt hàng xe | Chuẩn Odoo |
| Ngày đăng ký | Registration Date | Ngày đăng ký sở hữu | Chuẩn Odoo |
| Ngày huỷ | Cancellation Date | Ngày hủy bỏ biển số | Chuẩn Odoo |
| Ngày hợp đồng đầu tiên | First Contract Date | Ngày ký hợp đồng đầu tiên | Chuẩn Odoo |
| Màu sắc | Color | Màu sắc của xe | Chuẩn Odoo |
| Trạng thái | State | Tình trạng hiện tại của xe | Chuẩn Odoo |
| Vị trí | Location | Vị trí đỗ xe hiện tại | Chuẩn Odoo |
| Số ghế | Seats Number | Số lượng ghế ngồi | Chuẩn Odoo |
| Đời xe | Model Year | Đời xe sản xuất | Chuẩn Odoo |
| Số cửa | Doors Number | Số lượng cửa xe | Chuẩn Odoo |
| Thẻ | Tags | Các thẻ định danh xe | Chuẩn Odoo |
| Chỉ số công tơ mét cuối | Last Odometer | Chỉ số công tơ mét hiện tại | Chuẩn Odoo |
| Đơn vị công tơ mét | Odometer Unit | Đơn vị đo công tơ mét | Chuẩn Odoo |
| Hệ dẫn động | Transmission | Hệ thống truyền động | Chuẩn Odoo |
| Loại nhiên liệu | Fuel Type | Loại nhiên liệu sử dụng | Chuẩn Odoo |
| Mã lực | Horsepower | Mã lực của xe | Chuẩn Odoo |
| Thuế theo mã lực | Horsepower Taxation | Mức thuế theo mã lực | Chuẩn Odoo |
| Công suất | Power | Công suất động cơ | Chuẩn Odoo |
| Phát thải CO2 | CO2 Emissions | Mức phát thải CO2 | Chuẩn Odoo |
| Tiêu chuẩn CO2 | CO2 Standard | Tiêu chuẩn phát thải CO2 | Chuẩn Odoo |
| Danh mục | Category | Phân loại dòng xe. | Chuẩn Odoo |
| Hình ảnh 128 | Image 128 | Hiển thị hình ảnh dòng xe. | Chuẩn Odoo |
| Có hợp đồng gia hạn | Has Contracts to renew | Đánh dấu hợp đồng sắp đến hạn. | Chuẩn Odoo |
| Có hợp đồng quá hạn | Has Contracts Overdue | Đánh dấu hợp đồng đã quá hạn. | Chuẩn Odoo |
| Tên của hợp đồng để gia hạn | Name of contract to renew soon | Tên hợp đồng để gia hạn. | Chuẩn Odoo |
| Tổng các hợp đồng đến hạn hoặc quá hạn trừ một | Total of contracts due or overdue minus one | Tổng số hợp đồng đến hạn hoặc quá hạn. | Chuẩn Odoo |
| Trạng thái hợp đồng cuối cùng | Last Contract State | Trạng thái hợp đồng cuối cùng. | Chuẩn Odoo |
| Giá trị (bao gồm VAT) | Catalog Value (VAT Incl.) | Giá trị xe bao gồm thuế VAT. | Chuẩn Odoo |
| Giá trị mua | Purchase Value | Giá trị mua xe. | Chuẩn Odoo |
| Giá trị còn lại | Residual Value | Giá trị còn lại của xe. | Chuẩn Odoo |
| Kế hoạch đổi xe | Plan To Change Car | Đánh dấu kế hoạch đổi xe. | Chuẩn Odoo |
| Kế hoạch thay xe đạp | Plan To Change Bike | Đánh dấu kế hoạch thay xe đạp. | Chuẩn Odoo |
| Vehicle Type | Vehicle Type | Phân loại loại xe. | Chuẩn Odoo |
| Kiểu khung xe đạp | Bike Frame Type | Phân loại kiểu khung xe đạp. | Chuẩn Odoo |
| Hỗ trợ điện | Electric Assistance | Đánh dấu có hỗ trợ điện. | Chuẩn Odoo |
| Cỡ khung | Frame Size | - | Chuẩn Odoo |
| Hoạt động dịch vụ | Service Activity | Phân loại hoạt động dịch vụ. | Chuẩn Odoo |
| Thuộc tính | Properties | Các thuộc tính của xe. | Chuẩn Odoo |
| Mobility Card | Mobility Card | Mã thẻ Mobility. | Chuẩn Odoo |
| Tài xế (Nhân viên) | Driver (Employee) | Chọn nhân viên làm tài xế. | Chuẩn Odoo |
| Tài xế tương lai (Nhân viên) | Future Driver (Employee) | Chọn nhân viên làm tài xế tương lai. | Chuẩn Odoo |
| Cấp xe | Bookings | Danh sách các lượt cấp xe. | Tùy chỉnh Xboss |
| Số lượng booking | Bookings Count | Số lượng lượt booking. | Tùy chỉnh Xboss |
| Số thẻ nhiên liệu | Driver Fuel Card | Số thẻ nhiên liệu của tài xế. | Tùy chỉnh Xboss |
| Cho phép booking | Allow Booking | Cho phép đặt lịch booking. | Tùy chỉnh Xboss |
| Có sẵn | Is the Vehicle Available | Trạng thái xe có sẵn để sử dụng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Tự tính | tự tính từ Biển số xe, Biển số xe (có lưu) | - | Luôn sửa được |
| Vehicle Description | Người dùng nhập | - | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Fleet Manager | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Mã Quốc gia | Tự lấy | lấy từ Quốc gia | - | Luôn sửa được |
| Biển số xe | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Số khung | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Đầu móc rơ-mooc | Tự tính | mặc định False; tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Tài xế | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Future Driver | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Mô hình | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Nhãn hiệu | Tự lấy | lấy từ Mô hình | - | Luôn sửa được |
| Assignment Logs | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng hợp đồng | Tự tính | tự tính | - | Luôn sửa được |
| Dịch vụ | Tự tính | tự tính | - | Luôn sửa được |
| Chỉ số công tơ mét | Tự tính | tự tính | - | Luôn sửa được |
| Drivers History Count | Tự tính | tự tính | - | Luôn sửa được |
| Ngày phân công | Người dùng nhập | - | - | Luôn sửa được |
| Ngày đặt hàng | Người dùng nhập | - | - | Luôn sửa được |
| Ngày đăng ký | Người dùng nhập | mặc định fields.Date.today | - | Khóa khi luôn khóa trên một số màn hình |
| Ngày huỷ | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hợp đồng đầu tiên | Người dùng nhập | mặc định fields.Date.today | - | Luôn sửa được |
| Màu sắc | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | mặc định _get_default_state | - | Khóa khi luôn khóa trên một số màn hình |
| Vị trí | Người dùng nhập | - | - | Luôn sửa được |
| Số ghế | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Đời xe | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Số cửa | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Thẻ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Chỉ số công tơ mét cuối | Tự tính | tự tính | - | Luôn sửa được |
| Đơn vị công tơ mét | Người dùng nhập | mặc định km | Luôn bắt buộc | Luôn sửa được |
| Hệ dẫn động | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Loại nhiên liệu | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Mã lực | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Thuế theo mã lực | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Công suất | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Phát thải CO2 | Tự tính | tự tính từ Mô hình (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tiêu chuẩn CO2 | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Danh mục | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Hình ảnh 128 | Tự lấy | lấy từ Mô hình | - | Không sửa tay (tự tính hoặc tự lấy) |
| Có hợp đồng gia hạn | Tự tính | tự tính từ Hợp đồng | - | Luôn sửa được |
| Có hợp đồng quá hạn | Tự tính | tự tính từ Hợp đồng | - | Luôn sửa được |
| Tên của hợp đồng để gia hạn | Tự tính | tự tính từ Hợp đồng | - | Luôn sửa được |
| Tổng các hợp đồng đến hạn hoặc quá hạn trừ một | Tự tính | tự tính từ Hợp đồng | - | Luôn sửa được |
| Trạng thái hợp đồng cuối cùng | Tự tính | tự tính từ Hợp đồng | - | Luôn sửa được |
| Giá trị (bao gồm VAT) | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị mua | Người dùng nhập | - | - | Luôn sửa được |
| Giá trị còn lại | Người dùng nhập | - | - | Luôn sửa được |
| Kế hoạch đổi xe | Tự lấy | lấy từ Tài xế; gán thêm khi lưu mới | - | Luôn sửa được |
| Kế hoạch thay xe đạp | Tự lấy | lấy từ Tài xế; gán thêm khi lưu mới | - | Luôn sửa được |
| Vehicle Type | Tự lấy | lấy từ Mô hình | - | Luôn sửa được |
| Kiểu khung xe đạp | Người dùng nhập | - | - | Luôn sửa được |
| Hỗ trợ điện | Tự tính | tự tính từ Mô hình (có lưu) | - | Luôn sửa được |
| Cỡ khung | Người dùng nhập | - | - | Luôn sửa được |
| Hoạt động dịch vụ | Tự tính | tự tính từ Nhật ký các dịch vụ | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Mobility Card | Tự tính | tự tính từ Tài xế (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Tài xế (Nhân viên) | Tự tính | tự tính từ Tài xế (có lưu) | - | Luôn sửa được |
| Tài xế tương lai (Nhân viên) | Tự tính | tự tính từ Future Driver (có lưu) | - | Luôn sửa được |
| Cấp xe | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng booking | Tự tính | tự tính | - | Luôn sửa được |
| Số thẻ nhiên liệu | Tự lấy | lấy từ Tài xế | - | Luôn sửa được |
| Cho phép booking | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Có sẵn | Tự tính | tự tính từ Cấp xe | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Đơn vị công tơ mét:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| km | Đơn vị đo lường cho quãng đường |
| mi | Đơn vị đo lường cho quãng đường |

Giá trị của Hệ dẫn động:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thủ công | - |
| Tự động | - |

Giá trị của Trạng thái hợp đồng cuối cùng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhập về | - |
| Đang thực hiện | - |
| Đã hết hạn | - |
| Đã chốt | - |

Giá trị của Kiểu khung xe đạp:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Diamant | - |
| Trapez | - |
| Wave | - |

Giá trị của Hoạt động dịch vụ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không | - |
| Quá hạn | - |
| Hôm nay | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]
- Đầu móc rơ-mooc: mặc định False; tự tính từ Mô hình (có lưu)
- Ngày đăng ký: mặc định fields.Date.today
- Ngày hợp đồng đầu tiên: mặc định fields.Date.today
- Trạng thái: mặc định _get_default_state
- Đơn vị công tơ mét: mặc định km
- Cho phép booking: mặc định False

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Đầu móc rơ-mooc, Kế hoạch đổi xe (gán thêm khi lưu mới), Kế hoạch thay xe đạp (gán thêm khi lưu mới), Tên, Màu sắc, Số ghế, Đời xe, Số cửa, Hệ dẫn động, Loại nhiên liệu, Mã lực, Thuế theo mã lực, Công suất, Phát thải CO2, Tiêu chuẩn CO2, Danh mục, Hỗ trợ điện, Mobility Card, Tài xế (Nhân viên), Tài xế tương lai (Nhân viên)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Apply New Driver | ẩn khi không Future Driver | - | Chuẩn Odoo | có |
| open_assignation_logs | luôn hiện | - | Chuẩn Odoo | có |
| return_action_to_open | luôn hiện | - | Chuẩn Odoo | có |
| action_open_employee | ẩn khi không Tài xế (Nhân viên) | Officer: Manage all employees | Chuẩn Odoo | có |
| action_view_bookings | luôn hiện | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Xem đặt chỗ xe trên Phương tiện
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống hiển thị danh sách đặt chỗ xe liên quan đến Phương tiện đang chọn.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Apply New Driver
- Kích hoạt: nút Apply New Driver trên Phương tiện
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái không Future Driver.
- Các bước xử lý:
  1. Hệ thống tìm tất cả Phương tiện cùng loại với Phương tiện hiện tại mà có Tài xế thuộc danh sách Future Driver.
  2. Hệ thống xóa Tài xế của các Phương tiện tìm được.
  3. Hệ thống đóng lịch sử của các Phương tiện tìm được với ngày hiện tại.
  4. Đối với Phương tiện hiện tại, nếu loại Phương tiện là xe máy, hệ thống cập nhật trường kế hoạch thay đổi xe máy của Tài xế tương lai thành False.
  5. Đối với Phương tiện hiện tại, nếu loại Phương tiện là ô tô, hệ thống cập nhật trường kế hoạch thay đổi ô tô của Tài xế tương lai thành False.
  6. Hệ thống cập nhật Tài xế của Phương tiện hiện tại bằng Tài xế tương lai.
  7. Hệ thống xóa dữ liệu ở trường Future Driver của Phương tiện hiện tại.
- Dữ liệu tự lấy: Future Driver và Tài xế lấy từ Phương tiện
- Kết quả: Future Driver và Tài xế thay đổi giá trị; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Nhập về trên Phương tiện
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy mã định danh của phương tiện hiện tại từ ngữ cảnh.
  2. Hệ thống xác định hành động cửa sổ dựa trên mã định danh trong ngữ cảnh.
  3. Hệ thống cập nhật ngữ cảnh hành động với thông tin phương tiện hiện tại và bỏ qua nhóm.
  4. Hệ thống lọc danh sách hiển thị theo phương tiện hiện tại.
  5. Hệ thống mở giao diện hành động.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Nhật ký phân bổ trên Phương tiện
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách nhật ký phân bổ của phương tiện hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem thông tin tài xế trên Phương tiện
- Ai được chạy: Officer: Manage all employees. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: không Tài xế (Nhân viên). Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ xem thông tin của Nhân viên được chọn trong trường Tài xế (Nhân viên)
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Số lượng booking
Số lượng booking là tổng số bản ghi đặt chỗ của phương tiện có thời điểm dừng lớn hơn hoặc bằng thời điểm hiện tại.
*   Công thức: Số lượng booking = Tổng số bản ghi có `stop_datetime` >= hiện tại và thuộc về phương tiện này.
*   Làm tròn: Không có.
*   Ngày: Tính từ thời điểm hiện tại.
*   Tỷ giá: Không có.
*   Trường hợp biên: Nếu không có bản ghi nào thỏa mãn điều kiện, giá trị là 0.

Có sẵn
Trạng thái này xác định phương tiện có đang được sử dụng hay không dựa trên các bản ghi đặt chỗ đang hoạt động.
*   Công thức: Có sẵn = (ID phương tiện không nằm trong danh sách các bản ghi đặt chỗ có `start_datetime` <= hiện tại, `end_datetime` >= hiện tại và trạng thái là 'xác nhận' hoặc 'hoàn thành').
*   Làm tròn: Không có.
*   Ngày: Tính đến thời điểm hiện tại.
*   Tỷ giá: Không có.
*   Trường hợp biên: Nếu không có bản ghi nào đang hoạt động, phương tiện được coi là Có sẵn.

Tên
Tên của phương tiện được hiển thị theo định dạng kết hợp giữa Biển số xe và Tên tài xế.
*   Công thức: Tên = Biển số xe / (Tên tài xế hoặc 'Không có tài xế').
*   Làm tròn: Không có.
*   Ngày: Không có.
*   Tỷ giá: Không có.
*   Trường hợp biên: Nếu không có Biển số xe, hệ thống hiển thị 'No Plate'. Nếu không có tài xế, hệ thống hiển thị 'No Driver'.

Tổng các hợp đồng đến hạn hoặc quá hạn trừ một
Số lượng này dùng để hiển thị thông báo về các hợp đồng cần gia hạn.
*   Công thức: Tổng các hợp đồng đến hạn hoặc quá hạn trừ một = (Tổng số hợp đồng có trạng thái 'mở' hoặc 'hết hạn' và có ngày hết hạn mà ngày hết hạn nhỏ hơn ngày hiện tại hoặc nằm trong khoảng thời gian cảnh báo) - 1.
*   Làm tròn: Không có.
*   Ngày: Tính đến ngày hiện tại.
*   Tỷ giá: Không có.
*   Trường hợp biên: Nếu tổng số hợp đồng thỏa mãn điều kiện là 0, kết quả hiển thị sẽ là -1.

> **Lưu ý:** Việc trừ 1 được thực hiện nhằm mục đích hiển thị trên giao diện.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Đang thực hiện | Nhập về | Đã hết hạn | Đã chốt |
| :--- | :--- | :--- | :--- | :--- |
| Biển số xe | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Số khung | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Tài xế | Khóa khi luôn khóa trên một số màn hàng | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Future Driver | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Mô hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Ngày đăng ký | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Thẻ | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Phát thải CO2 | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |
| Hình ảnh 128 | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Mobility Card | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình | Khóa khi luôn khóa trên một số màn hình |

Chi tiết thêm/xóa:
- Việc thêm mới Phương tiện chưa xác định [?].
- Việc xóa Phương tiện chưa xác định [?].

Xóa chứng từ:
- Việc xóa Phương tiện chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có cấu hình Cron cho nghiệp vụ này.

Không có hành động tự động nào được thiết lập.

Không có thông báo qua email nào được thiết lập.

Không có việc cần làm nào được thiết lập.

Hệ thống theo dõi các thay đổi sau trên Phương tiện:
- Đang hoạt động
- Biển số xe
- Tài xế
- Future Driver
- Mô hình
- Ngày huỷ
- Trạng thái
- Phát thải CO2
- Tài xế (Nhân viên)
- Tài xế tương lai (Nhân viên)
- Cho phép booking

Hệ thống thực hiện tác động phụ khi cập nhật bản ghi:
- Lập lịch hoạt động [?]

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống tự động tạo và ghi nhận các dữ liệu liên quan đến quản lý phương tiện:

Nhật ký công tơ mét cho từng xe
Hệ thống thực hiện ghi nhận dữ liệu khi có hành động cập nhật công tơ mét.

Lịch sử tài xế của một xe
Hệ thống tự động tạo lịch sử tài xế khi có hành động liên quan đến việc gán tài xế cho xe.

Các hành vi liên quan đến kế toán, kho, dự án và lương chưa xác định [?].

## Báo cáo liên quan

Mở tại mục Phương tiện.
Người xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Phương tiện.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: chưa xác định [?].
Khổ giấy: chưa xác định [?].
In nhiều bản ghi ra một tài liệu hay gộp: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Có lưu bản in thành tệp đính kèm không: chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi dựa trên quyền hạn của người dùng và nhóm chức năng. Quy tắc lọc được gộp từ quyền truy cập mẫu và quyền của nhóm; các quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Đối với dữ liệu đa công ty, hệ thống kiểm tra trường Công ty và áp dụng quy tắc lọc theo công ty đang chọn. Các trường, nút và menu sẽ bị ẩn hoặc hiển thị tùy thuộc vào nhóm chức năng được gán cho người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo nghiệp vụ hệ thống.

Người dùng thuộc nhóm Người dùng xe chỉ thấy xe có ID tài xế trùng với ID đối tác của chính họ. Quản trị viên xe có toàn quyền trên xe. Nhân viên nhân sự có quyền đọc xe có gán nhân viên lái xe hoặc nhân viên lái xe dự phòng. Các quyền khác của người dùng thuộc các nhóm khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Assignment Logs | Danh sách dòng con của chứng từ | Lịch sử tài xế của một xe |
| Nhật ký các dịch vụ | Danh sách dòng con của chứng từ | Các dịch vụ cho xe |
| Hợp đồng | Danh sách dòng con của chứng từ | Vehicle Contract |
| Cấp xe | Danh sách dòng con của chứng từ | Cấp xe |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-008 | Trường Bookings không xuất hiện trên giao diện người dùng. | Người dùng không thể thấy hoặc tương tác với trường Bookings trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/fleet_vehicle.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được gán vào giao diện. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/fleet_vehicle.md](../../_tech/hanh_chinh/fleet_vehicle.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
