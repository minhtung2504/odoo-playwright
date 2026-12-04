---
title: Thiết bị bảo trì
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: maintenance.equipment
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Thiết bị bảo trì

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý thiết bị bảo trì với các trạng thái Có sẵn, Đã cấp và Đã hư hỏng.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản lý thiết bị có quyền xem, tạo, sửa và xóa thiết bị.
- [Quy trình](#quy-trình): Người dùng tạo mới thiết bị, thực hiện hành động từ thiết bị, hành động phân bổ thiết bị, hành động chuyển kho thiết bị và thu hồi thiết bị.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Return cập nhật trường Nhân viên và phòng ban về giá trị trống khi thiết bị ở trạng thái Có thể thu hồi.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi bấm nút Return nếu không tìm thấy lịch sử cấp phát hoặc khi lưu thiết bị có mã trùng hoặc số sê-ri trùng.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Thiết bị bảo trì: Làm thế nào để thu hồi thiết bị?
Cách hỏi khác: Cách thu hồi thiết bị; Nút Return dùng làm gì
Nhấn nút Return khi thiết bị ở trạng thái Có thể thu hồi. Hệ thống kiểm tra lịch sử cấp phát gần nhất và chuyển hướng người dùng đến giao diện Cấp phát thiết bị của bản ghi đó. Hệ thống cập nhật trường Nhân viên và phòng ban về giá trị trống.
Xem mục Return.

#### Thiết bị bảo trì: Tại sao không thể bấm nút Return?
Cách hỏi khác: Lỗi khi bấm Return; Tại sao báo No allocation found
Hệ thống báo lỗi "No allocation found for this equipment." khi không tìm thấy lịch sử cấp phát cho thiết bị. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Thiết bị bảo trì: Làm thế nào để chuyển thiết bị sang trạng thái Đã cấp?
Cách hỏi khác: Cách chuyển sang Đã cấp; Cấp phát thiết bị
Nhấn nút Cấp phát thiết bị khi thiết bị đang ở trạng thái Có sẵn.
Xem mục Quy trình.

#### Thiết bị bảo trì: Làm thế nào để chuyển thiết bị sang trạng thái Đã hư hỏng?
Cách hỏi khác: Cách chuyển sang Đã hư hỏng; Xuất kho thiết bị
Nhấn nút Xuất kho thiết bị khi thiết bị đang ở trạng thái Có sẵn.
Xem mục Quy trình.

#### Thiết bị bảo trì: Làm thế nào để hệ thống tự động tạo mã thiết bị?
Cách hỏi khác: Cách tạo mã tự động; Mã thiết bị tự sinh
Hệ thống tự động tạo chuỗi mã ngẫu nhiên dựa trên độ dài cấu hình khi tạo mới nếu trường Mã thiết bị chưa có giá trị. Hệ thống kiểm tra tính duy nhất của mã trước khi gán vào thiết bị.
Xem mục Tạo mới.

#### Thiết bị bảo trì: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo mới
Hệ thống mặc định các giá trị sau: Đang hoạt động là True, Được sử dụng bởi là Nhân viên, Tạo từ lô hàng là False và Danh mục thiết bị theo màn hình hoặc nút mở chứng từ.
Xem mục Giá trị tự động điền.

#### Thiết bị bảo trì: Trường Mã thiết bị có thể sửa sau khi tạo không?
Cách hỏi khác: Sửa mã thiết bị, Mã thiết bị có cho sửa không
Trường Mã thiết bị bị khóa khi Tạo từ lô hàng.
Xem mục Sửa và xóa theo trạng thái.

#### Thiết bị bảo trì: Ai có quyền quản trị thiết bị?
Cách hỏi khác: Quyền quản trị thiết bị, Ai được quản trị thiết bị
Người dùng thuộc nhóm Quản lý thiết bị có quyền xem, tạo, sửa và xóa thiết bị. Vai trò Quản trị viên thiết bị có quyền quản trị thiết bị [?].
Xem mục Phân quyền.

#### Thiết bị bảo trì: Nút Return có tác động gì đến dữ liệu?
Cách hỏi khác: Nút Return làm gì, Tác động của nút Return
Hệ thống cập nhật trường Nhân viên và phòng ban về giá trị trống. Hệ thống không sinh chứng từ mới và không có tác động phụ.
Xem mục Return.

#### Thiết bị bảo trì: Dữ liệu trên báo cáo QR Code lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu QR Code, Báo cáo QR Code lấy từ đâu
Nguồn dữ liệu của báo cáo QR Code là từ Thiết bị bảo trì.
Xem mục QR Code.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập menu: Maintenance ‣ Equipment.

Các danh mục cần khai báo trước:
- Người sở hữu
- Danh mục thiết bị
- Nhà cung cấp
- Giao cho nhân viên
- Giao cho phòng ban
- Cấp phát lần cuối
- Số sê-ri giao nhận
- Sản phẩm liên kết
- Địa điểm kho hiện tại
- Job Order

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Có sẵn -> Đã cấp / Đã hư hỏng

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Có sẵn | Đã cấp | Cấp phát thiết bị | - | - |
| Có sẵn | Đã hư hỏng | Xuất kho thiết bị | - | - |
| Đã cấp | Có sẵn | Return | - | Không Có thể thu hồi |
| Có sẵn | - | Yêu cầu thiết bị | - | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới thiết bị bảo trì
1. Truy cập menu Equipment > Maintenance Equipments.
2. Chọn nút tạo mới.
3. Nhập các thông tin bắt buộc:
   - Tên thiết bị
   - Được sử dụng bởi
   - Mã thiết bị
4. Nhấn nút lưu để hoàn tất.
Kết quả: Hệ thống tạo mới thiết bị bảo trì với các thông tin đã nhập.

### Thực hiện các hành động trên thiết bị
Người dùng có thể thực hiện các hành động sau tùy vào trạng thái của thiết bị:
- Hành động từ thiết bị: Nhấn nút tương ứng với hành động từ thiết bị.
- Hành động phân bổ thiết bị: Nhấn nút tương ứng với hành động phân bổ thiết bị.
- Hành động chuyển kho thiết bị: Nhấn nút tương ứng với hành động chuyển kho thiết bị.
- Thu hồi thiết bị: Nhấn nút Return khi thiết bị ở trạng thái không thể thu hồi.

Kết quả: Hệ thống thực hiện hành động tương ứng với nút được chọn.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Cấp phát thiết bị từ trạng thái Có sẵn

Kịch bản này mô tả quy trình cấp phát thiết bị từ kho đến cho nhân viên.

1. Người dùng chọn thiết bị đang ở trạng thái Có sẵn.
2. Người dùng nhấn nút Cấp phát thiết bị.
3. Hệ thống chuyển trạng thái thiết bị sang Đã cấp.
4. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Thiết bị: Máy tính xách tay
- Trạng thái ban đầu: Có sẵn
- Trạng thái sau khi cấp phát: Đã cấp
- Bút toán: Nợ/Có theo trường cấu hình

### Thu hồi thiết bị từ trạng thái Đã cấp

Kịch bản này mô tả quy trình thu hồi thiết bị khi thiết bị có thể thu hồi.

1. Người dùng chọn thiết bị đang ở trạng thái Đã cấp.
2. Người dùng nhấn nút Return.
3. Hệ thống kiểm tra điều kiện thiết bị có trạng thái Có thể thu hồi.
4. Hệ thống kiểm tra lịch sử cấp phát gần nhất của thiết bị.
5. Hệ thống chuyển hướng người dùng đến giao diện Cấp phát thiết bị của bản ghi cấp phát gần nhất.
6. Hệ thống cập nhật trường Nhân viên và phòng ban về giá trị trống.
7. Hệ thống chuyển trạng thái thiết bị về Có sẵn.
8. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Thiết bị: Máy in
- Trạng thái ban đầu: Đã cấp
- Trạng thái sau khi thu hồi: Có sẵn
- Bút toán: Nợ/Có theo trường cấu hình

> **Lưu ý:** Hệ thống không cho phép thực hiện nút Return nếu thiết bị không ở trạng thái Có thể thu hồi.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (35 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên thiết bị | Equipment Name | Tên thiết bị | Chuẩn Odoo |
| Đang hoạt động | Active | - | Chuẩn Odoo |
| Người sở hữu | Owner | - | Chuẩn bị ghi đè |
| Danh mục thiết bị | Equipment Category | - | Chuẩn Odoo |
| Nhà cung cấp | Vendor | - | Chuẩn Odoo |
| Mã nhà cung cấp | Vendor Reference | - | Chuẩn Odoo |
| Vị trí | Location | - | Chuẩn Odoo |
| Mô hình | Model | - | Chuẩn Odoo |
| Số sê-ri | Serial Number | - | Chuẩn bị ghi đè |
| Ngày giao | Assigned Date | - | Chuẩn bị ghi đè |
| Chi phí | Cost | - | Chuẩn Odoo |
| Ghi chú | Note | - | Chuẩn Odoo |
| Ngày hết hạn bảo hành | Warranty Expiration Date | - | Chuẩn Odoo |
| Mã màu | Color Index | - | Chuẩn Odoo |
| Ngày chuyển thành phế liệu | Scrap Date | - | Chuẩn Odoo |
| Bảo dưỡng | Maintenance Ids | - | Chuẩn Odoo |
| Giao cho nhân viên | Assigned Employee | - | Chuẩn bị ghi đè |
| Giao cho phòng ban | Assigned Department | - | Chuẩn bị ghi đè |
| Được sử dụng bởi | Used By | - | Chuẩn bị ghi đè |
| Trạng thái | Status | - | Tùy chỉnh Xboss |
| Có thể thu hồi | Returnable | - | Tùy chỉnh Xboss |
| Mã thiết bị | Code | - | Tùy chỉnh Xboss |
| Cấp phát lần cuối | Last Allocate Id | - | Tùy chỉnh Xboss |
| Cấp | Allocations | - | Tùy chỉnh Xboss |
| Số lượt cấp | Allocations Count | - | Tùy chỉnh Xboss |
| Số sê-ri giao nhận | Logistics Serial Number | The unique logistics serial number that associated with the Equipment | Tùy chỉnh Xboss |
| Tạo từ lô hàng | Created from Stock Lot | - | Tùy chỉnh Xboss |
| Sản phẩm liên kết | Associated Product | - | Tùy chỉnh Xboss |
| Địa điểm kho hiện tại | Current Stock Location | - | Tùy chỉnh Xboss |
| Lịch sử dịch chuyển | Move History | - | Tùy chỉnh Xboss |
| Số lượng lịch sử dịch chuyển | Move History Count | - | Tùy chỉnh Xboss |
| Equipment Checklist | Equipment Checklist | - | Tùy chỉnh Xboss |
| Maintenance Planned Material | Maintenance Planned Material | - | Tùy chỉnh Xboss |
| Job Order | Job Order | - | Tùy chỉnh Xboss |
| Tình trạng tài sản | Asset Status | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên thiết bị | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Người sở hữu | Tự tính | tự tính từ Giao cho nhân viên, Giao cho phòng ban, Được sử dụng bởi (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Danh mục thiết bị | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Nhà cung cấp | Người dùng nhập | - | - | Luôn sửa được |
| Mã nhà cung cấp | Người dùng nhập | - | - | Luôn sửa được |
| Vị trí | Người dùng nhập | - | - | Luôn sửa được |
| Mô hình | Người dùng nhập | - | - | Luôn sửa được |
| Số sê-ri | Tự tính | tự tính từ Số sê-ri giao nhận (có lưu) | - | Luôn sửa được |
| Ngày giao | Tự tính | tự tính từ Được sử dụng bởi (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Chi phí | Người dùng nhập | - | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hết hạn bảo hành | Người dùng nhập | - | - | Luôn sửa được |
| Mã màu | Người dùng nhập | - | - | Luôn sửa được |
| Ngày chuyển thành phế liệu | Người dùng nhập | - | - | Luôn sửa được |
| Bảo dưỡng | Người dùng nhập | - | - | Luôn sửa được |
| Giao cho nhân viên | Tự tính | tự tính từ Được sử dụng bởi (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Giao cho phòng ban | Tự tính | tự tính từ Được sử dụng bởi (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Được sử dụng bởi | Hệ thống điền | mặc định Nhân viên | Luôn bắt buộc | Không sửa tay |
| Trạng thái | Tự tính | tự tính từ Ngày chuyển thành phế liệu, Giao cho nhân viên, Giao cho phòng ban (có lưu) | - | Luôn sửa được |
| Có thể thu hồi | Tự tính | tự tính từ Được sử dụng bởi, Giao cho nhân viên, Giao cho phòng ban | - | Luôn sửa được |
| Mã thiết bị | Người dùng nhập | gán thêm khi lưu mới | Luôn bắt buộc | Luôn sửa được |
| Cấp phát lần cuối | Tự tính | tự tính từ Cấp (có lưu) | - | Luôn sửa được |
| Cấp | Người dùng nhập | - | - | Luôn sửa được |
| Số lượt cấp | Tự tính | tự tính từ Cấp | - | Luôn sửa được |
| Số sê-ri giao nhận | Người dùng nhập | - | - | Khóa khi Tạo từ lô hàng |
| Tạo từ lô hàng | Hệ thống điền | mặc định False | - | Không sửa tay |
| Sản phẩm liên kết | Tự lấy | lấy từ Số sê-ri giao nhận | - | Khóa khi Tạo từ lô hàng |
| Địa điểm kho hiện tại | Tự tính | tự tính từ Số sê-ri giao nhận (có lưu) | - | Luôn sửa được |
| Lịch sử dịch chuyển | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng lịch sử dịch chuyển | Tự tính | tự tính từ Lịch sử dịch chuyển | - | Luôn sửa được |
| Equipment Checklist | Người dùng nhập | - | - | Luôn sửa được |
| Maintenance Planned Material | Người dùng nhập | - | - | Luôn sửa được |
| Job Order | Hệ thống điền | - | - | Không sửa tay |
| Tình trạng tài sản | Hệ thống điền | - | - | Không sửa tay |

### Trường lựa chọn

Giá trị của Được sử dụng bởi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Bộ phận | - |
| Nhân viên | - |
| Khác | - |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có sẵn | - |
| Đã cấp | - |
| Đã hư hỏng | - |

Giá trị của Tình trạng tài sản:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dự thảo | - |
| Đang khấu hao | - |
| Nhập kho | - |
| Bán | - |
| Đã tiêu huỷ | - |
| Đóng | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Được sử dụng bởi: mặc định Nhân viên
- Tạo từ lô hàng: mặc định False
- Danh mục thiết bị: mặc định theo màn hình hoặc nút mở chứng từ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Mã thiết bị (gán thêm khi lưu mới), Người sở hữu, Số sê-ri, Ngày giao, Giao cho nhân viên, Giao cho phòng ban, Trạng thái, Cấp phát lần cuối, Địa điểm kho hiện tại

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| %(hr_equipment_request_action_from_equipment)d | luôn hiện | - | - | có |
| Return | ẩn khi không Có thể thu hồi | - | Tùy chỉnh Xboss | có |
| %(hr_equipment_allocation_request_action_from_equipment)d | luôn hiện | - | - | có |
| %(hr_equipment_request_stock_move_from_equipment)d | luôn hiện | - | - | có |

#### Return
- Kích hoạt: nút Return trên Thiết bị bảo trì
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Có thể thu hồi.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu thiết bị có lịch sử cấp phát gần nhất.
  2. Hệ thống chuyển hướng người dùng đến giao diện Cấp phát thiết bị của bản ghi cấp phát gần nhất.
  3. Hệ thống cập nhật trường Nhân viên và phòng ban về giá trị trống.
- Dữ liệu tự lấy: không có
- Kết quả: trường Nhân viên và phòng ban đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra mã thiết bị nếu trường Mã thiết bị chưa có giá trị.
  2. Hệ thống tạo chuỗi mã ngẫu nhiên dựa trên độ dài cấu hình.
  3. Hệ thống kiểm tra tính duy nhất của mã trong hệ thống.
  4. Hệ thống gán mã ngẫu nhiên vào trường Mã thiết bị.
  5. Hệ thống thực hiện tạo mới thiết bị.
  6. Hệ thống đăng ký nhận thông báo cho người sở hữu thiết bị.
  7. Hệ thống đăng ký nhận thông báo cho người quản lý bộ phận hoặc nhân viên được giao thiết bị.
- Dữ liệu tự lấy: Mã thiết bị lấy từ chuỗi ngẫu nhiên của hệ thống
- Kết quả: Thiết bị bảo trì mới được tạo ở trạng thái Có sẵn; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Return | "No allocation found for this equipment." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Equipment code must be unique" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Another asset already exists with this serial number!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Có sẵn | Đã cấp | Đã hư hỏng |
| :--- | :--- | :--- | :--- |
| Người sở hữu | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày giao | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Giao cho nhân viên | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Giao cho phòng ban | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Được sử dụng bởi | Không sửa tay | Không sửa tay | Không sửa tay |
| Số sê-ri giao nhận | Khóa khi Tạo từ lô hàng | Khóa khi Tạo từ lô hàng | Khóa khi Tạo từ lô hàng |
| Tạo từ lô hàng | Không sửa tay | Không sửa tay | Không sửa tay |
| Sản phẩm liên kết | Khóa khi Tạo từ lô hàng | Khóa khi Tạo từ lô hàng | Khóa khi Tạo từ lô hàng |
| Job Order | Không sửa tay | Không sửa tay | Không sửa tay |
| Tình trạng tài sản | Không sửa tay | Không sửa tay | Không sửa tay |

Chi tiết thêm/xóa:
- Chưa xác định [?]
- Chưa xác định [?]

Xóa chứng từ:
- Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### QR Code
Mở tại menu Thiết bị bảo trì.
Người xem: Không có.
Tham số lọc: Không có.
Nguồn dữ liệu: Thiết bị bảo trì.
Điều kiện chọn dòng: Không có.
Định dạng: PDF.
Khổ giấy: Không có.
In nhiều bản ghi: Không có.
Ngôn ngữ in: Không có.
Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| equipment manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý thiết bị có quyền xem, tạo, sửa và xóa thiết bị. Người dùng thông thường chỉ có quyền xem thiết bị mà họ theo dõi.

Quy tắc lọc bản ghi áp dụng cho mọi người và nhóm. Hệ thống gộp quyền truy cập mẫu dữ liệu từ các nhóm và quy tắc lọc bản ghi. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó.

Đối với dữ liệu đa công ty, mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Một số chức năng được thực hiện vượt phân quyền để đảm bảo vận hành hệ thống.

Vai trò Quản trị viên thiết bị có quyền quản trị thiết bị [?]. Người dùng thông thường có quyền xem thiết bị họ theo dõi [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Bảo dưỡng | Danh sách dòng con của chứng từ | Yêu cầu Bảo trì |
| Cấp | Danh sách dòng con của chứng từ | Yêu cầu cấp thiết bị |
| Lịch sử dịch chuyển | Danh sách dòng con của chứng từ | Chuyển sản phẩm (Chi tiết phiếu kho) |
| Maintenance Planned Material | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-030 | Trường Số lần phân bổ cuối cùng chưa được hiển thị trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/maintenance_equipment.md#trường) | Giúc nguyên vì trường này được sử dụng để phục vụ logic xử lý nút Trả lại. |
| HT-HC-031 | Trường Allocations không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/maintenance_equipment.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán số lượng và trạng thái phân bổ. |
| HT-HC-032 | Trường Lịch sử di chuyển không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/maintenance_equipment.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong báo cáo hoặc các view khác chưa được quét. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/maintenance_equipment.md](../../_tech/hanh_chinh/maintenance_equipment.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
