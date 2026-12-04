---
title: Kho
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: stock.warehouse
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Kho

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hệ thống quản lý kho hàng và các vị trí lưu trữ.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn và thiết lập các tuyến đường vận chuyển qua nút Routes.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Tạo mới tự động tạo chuỗi số, loại thao tác và quy trình cho kho.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi tên kho hoặc tên viết tắt trùng lặp.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kho: Tại sao không lưu được khi tên kho hoặc tên viết tắt bị trùng?
Cách hỏi khác: Lỗi trùng tên kho là gì?; Tại sao báo lỗi tên kho không duy nhất?
Hệ thống báo lỗi "The name of the warehouse must be unique per company!" hoặc "The short name of the warehouse must be unique per company!" do ràng buộc cơ sở dữ liệu yêu cầu tên kho và tên viết tắt phải là duy nhất trong cùng một công ty. Xem mục Quy tắc chặn.

#### Kho: Hệ thống tự động điền những thông tin nào khi tạo mới Kho?
Cách hỏi khác: Các trường mặc định khi tạo mới là gì?; Khi tạo mới Kho có trường nào tự động điền không?
Hệ thống mặc định các trường sau: Kho hàng là tên kho, Đang hoạt động là True, Công ty và Địa chỉ được tính lúc tạo mới, Lô hàng đang nhập là Nhận hàng trực tiếp (1 bước), Lô hàng xuất đi là Giao hàng trực tiếp (1 bước), Trình tự là 10, Mua để tái cung ứng là True và Inter-Warehouse Transfer là int_one_step. Xem mục Giá trị tự động điền.

#### Kho: Bấm nút Tạo mới Kho thì hệ thống thực hiện những bước nào?
Cách hỏi khác: Quy trình tạo mới Kho gồm những gì?; Nút Tạo mới làm những gì?
Hệ thống kiểm tra quyền quản lý, xác định các bước nhận/giao hàng và thuộc tính vị trí kho, kích hoạt các vị trí hải quan nếu có cấu hình, tạo mới Kho, sinh các chuỗi số và loại thao tác, tạo mới các quy trình và quy tắc bổ sung hàng, cập nhật các quy trình toàn cầu, tạo quy trình lựa chọn giữa các kho và cập nhật vị trí chuyển tiếp cho đối tác nếu có. Xem mục Nút bấm và chức năng.

#### Kho: Làm thế nào để xem danh sách các vị trí lưu trữ?
Cách hỏi khác: Xem danh sách vị trí ở đâu?; Cách xem danh sách vị trí lưu trữ?
Nhấn nút locations để xem danh sách các vị trí lưu trữ. Xem mục Quy trình xử lý Kho.

#### Kho: Làm thế nào để tạo mới Kho?
Cách hỏi khác: Các bước tạo mới Kho?; Cách tạo mới Kho?
Chọn Routes để bắt đầu quy trình, nhập các thông tin bắt buộc gồm Kho hàng, Công ty, Vị trí chỉ xem, Vị trí tồn kho, Tên viết tắt, Lô hàng đang nhập, Lô hàng xuất đi, sau đó nhấn locations để lưu và hoàn tất. Xem mục Tạo mới Kho.

#### Kho: Các trường nào có thể chỉnh sửa sau khi tạo?
Cách hỏi khác: Có thể sửa các trường nào sau khi tạo kho?; các trường nào bị khóa không cho sửa?
Các trường như Công ty, Vị trí chỉ xem, Vị trí tồn kho, Vị trí nhập kho, Vị trí kiểm soát chất lượng, Vị trí xuất kho, Vị trí đóng gói, Kiểu lấy hàng, Kiểu đóng gói, Loại xuất hàng, Loại, Loại nội bộ, Quy tắc nhập khẩu, Quy tắc MTO nhập khẩu, Nhập khẩu - địa điểm thông quan, Xuất khẩu - địa điểm thông quan, Kiểu nhập khẩu, Kiểu thông quan hàng nhập khẩu, Kiểu thông quan hàng xuất khẩu, Kiểu xuất khẩu, Tuyến nhập khẩu, Tuyến xuất khẩu, Internal Receipt và Internal Delivery đều bị khóa khi luôn khóa trên một số màn hình. Trường Công ty và Inter-Warehouse Transfer không cho sửa tay. Xem mục Sửa và xóa theo trạng thái.

#### Kho: Ai có quyền quản lý và chỉnh sửa kho hàng?
Cách hỏi khác: Ai được phép xem hoặc sửa dữ liệu kho?; quyền hạn của vai trò Quản lý kho là gì?
Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc đa công ty cho Kho hàng. Vai trò Quản lý kho có quyền Đọc, Ghi, Tạo và Xóa trên Kho hàng. Các vai trò Nhân viên mua hàng, Nhân viên bán hàng và Quản lý mua hàng có quyền Đọc trên Kho hàng. Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng được gán. Xem mục Phân quyền.

#### Kho: Khi tạo mới kho, hệ thống tự động thực hiện những hành động gì khác?
Cách hỏi khác: Tạo mới kho có tác động đến phân hệ nào khác không?; hệ thống tự động tạo gì khi tạo kho?
Khi tạo mới Kho, hệ thống tự động tạo mới các chuỗi số (sequences) và loại thao tác (picking types) cho Kho. Hệ thống tạo mới các quy trình (routes) và quy tắc bổ sung hàng (push/stock rules). Hệ thống tạo các quy trình lựa chọn để bổ sung hàng từ Kho này sang Kho khác. Nếu có đối tác được chỉ định, hệ thống cập nhật vị trí chuyển tiếp cho đối tác đó. Xem mục Nút bấm và chức năng.

#### Kho: Hệ thống tự động cập nhật dữ liệu ở đâu khi có sự tác động vào dữ liệu kho?
Cách hỏi khác: Khi cập nhật dữ liệu kho thì hệ thống tự động làm gì?; các liên kết phân hệ khác của kho là gì?
Khi tạo hoặc cập nhật dữ liệu, hệ thống thực hiện các hành động sau: Hệ thống tạo hoặc cập nhật dữ liệu tại Địa điểm kho; Quy tắc tồn kho; Tuyến cung ứng tồn kho; Liên hệ; Thiết lập Cấu hình. Các hành vi cụ thể chưa xác định [?]. Xem mục Liên kết phân hệ khác.

#### Kho: Làm thế nào để xem danh sách các vị trí lưu trữ?
Cách hỏi khác: Xem danh sách vị trí lưu trữ ở đâu?; cách xem danh sách vị trí lưu trữ?
Nhấn nút locations để xem danh sách các vị trí lưu trữ. Xem mục Quy trình xử lý Kho.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Inventory ‣ Configuration ‣ Warehouse Management ‣ Warehouses.

Các danh mục cần khai báo trước bao gồm:
* Công ty
* Địa chỉ
* Vị trí chỉ xem
* Vị trí tồn kho
* Vị trí nhập kho
* Vị trí kiểm soát chất lượng
* Vị trí xuất kho
* Vị trí đóng gói
* Kiểu lấy hàng
* Kiểu đóng gói
* Loại xuất hàng
* Loại
* Loại nội bộ
* Quy tắc nhập khẩu
* Quy tắc MTO nhập khẩu
* Nhập khẩu - địa điểm thông quan
* Xuất khẩu - địa điểm thông quan
* Kiểu nhập khẩu
* Kiểu thông quan hàng nhập khẩu
* Kiểu thông quan hàng xuất khẩu
* Kiểu xuất khẩu
* Tuyến nhập khẩu
* Tuyến xuất khẩu
* Sổ nhật ký kho
* Tài khoản định giá tồn kho

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình xử lý Kho

Các bước chính của chức năng:
1. Chọn và thiết lập các tuyến đường vận chuyển qua nút Routes.
2. Xem danh sách các vị trí lưu trữ qua nút locations.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Kho

1. Chọn Routes để bắt đầu quy trình.
2. Nhập các thông tin bắt buộc sau:
   - Kho hàng
   - Công ty
   - Vị trí chỉ xem
   - Vị trí tồn kho
   - Tên viết tắt
   - Lô hàng đang nhập
   - Lô hàng xuất đi
3. Nhấn locations để lưu và hoàn tất tạo mới.

Kết quả: Hệ thống ghi nhận thông tin kho mới với các trường bắt buộc đã nhập.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Thiết lập cấu hình Kho mới

Kịch bản này mô tả việc thiết lập các thông số cơ bản cho một Kho mới khi hệ thống được khởi tạo.

1. Người dùng tạo mới Kho.
2. Hệ thống kiểm tra nhóm quyền người dùng để cấp quyền quản lý nhiều kho hoặc nhiều vị trí.
3. Hệ thống xác định các bước nhận hàng và giao hàng dựa trên cấu hình mặc định.
4. Hệ thống xác định mã định danh và các thuộc tính của vị trí kho (như vị trí nhập hàng, kiểm tra chất lượng, v.v.).
5. Nếu có cấu hình cho phép nhập hàng để bổ sung, hệ thống sẽ kích hoạt các vị trí dành riêng cho khu vực hải quan nhập khẩu và xuất khẩu.
6. Hệ thống tạo mới Kho.
7. Hệ thống tạo mới các chuỗi số và loại thao tác cho Kho.
8. Hệ thống tạo mới các quy trình và quy tắc bổ sung hàng.
9. Hệ thống cập nhật các quy trình toàn cầu với quy tắc cụ thể của Kho.
10. Hệ thống tạo các quy trình lựa chọn để bổ sung hàng từ Kho này sang Kho khác.
11. Nếu có đối tác được chỉ định, hệ thống cập nhật vị trí chuyển tiếp cho đối tác đó.
12. Hệ thống cập nhật thuộc tính Kho cho các vị trí liên quan.

Kết quả:
- Hệ thống tạo mới Kho.
- Hệ thống sinh các chuỗi số, loại thao tác, quy trình và vị trí kho mới.
- Hệ thống cập nhật dữ liệu đối tác.

Số liệu minh họa:
- Kho mới: Kho A.
- Đối tác: Đối tác X.
- Các bước nhận hàng và giao hàng lấy từ cấu hình mặc định.
- Các bước nhập hàng bổ sung lấy từ cấu hình mặc định.

Bút toán:
- Chưa xác định [?].

### Xem danh sách tuyến đường vận chuyển

Kịch bản này mô tả việc xem và bổ sung các tuyến đường cho Kho.

1. Người dùng nhấn nút Routes trên Kho.
2. Hệ thống lấy danh sách các tuyến đường mặc định từ hệ thống.
3. Hệ thống bổ sung các tuyến đường từ trường Tuyến đường nhập hàng/nhập khẩu.
4. Hệ thống bổ sung các tuyến đường từ quy tắc kho nội bộ.
5. Hệ thống hiển thị danh sách các tuyến đường trong cửa sổ mới.

Kết quả:
- Hệ thống hiển thị danh sách các tuyến đường.

Số liệu minh họa:
- Tuyến đường mặc định: Tuyến 1, Tuyến 2.
- Tuyến đường nhập hàng/nhập khẩu: Tuyến 3.
- Quy tắc kho nội bộ: Tuyến 4.

Bút toán:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (41 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Kho hàng | Warehouse | Tên của kho hàng. | Chuẩn Odoo |
| Đang hoạt động | Active | Trạng thái hoạt động của kho. | Chuẩn Odoo |
| Công ty | Company | Công ty quản lý kho. | Chuẩn Odoo |
| Địa chỉ | Address | Địa chỉ liên kết với kho. | Chuẩn Odoo |
| Vị trí chỉ xem | View Location | Vị trí chỉ dùng để xem. | Chuẩn Odoo |
| Vị trí tồn kho | Location Stock | Vị trí lưu trữ tồn kho. | Chuẩn Odoo |
| Tên viết tắt | Short Name | Tên viết tắt của kho. | Chuẩn Odoo |
| Lô hàng đang nhập | Incoming Shipments | Quy trình nhận hàng mặc định. | Chuẩn Odoo |
| Lô hàng xuất đi | Outgoing Shipments | Quy trình xuất hàng mặc định. | Chuẩn Odoo |
| Vị trí nhập kho | Input Location | Vị trí nhập kho. | Chuẩn Odoo |
| Vị trí kiểm soát chất lượng | Quality Control Location | Vị trí kiểm soát chất lượng. | Chuẩn Odoo |
| Vị trí xuất kho | Output Location | Vị trí xuất kho. | Chuẩn Odoo |
| Vị trí đóng gói | Packing Location | Vị trí đóng gói. | Chuẩn Odoo |
| Kiểu lấy hàng | Pick Type | Kiểu lấy hàng. | Chuẩn Odoo |
| Kiểu đóng gói | Pack Type | Kiểu đóng gói. | Chuẩn Odoo |
| Loại xuất hàng | Out Type | Loại xuất hàng. | Chuẩn Odoo |
| Loại | In Type | Loại nhập hàng. | Chuẩn Odoo |
| Loại nội bộ | Internal Type | Loại chuyển nội bộ. | Chuẩn Odoo |
| Tái cung ứng từ | Resupply From | Danh sách kho cung cấp hàng. | Chuẩn Odoo |
| Trình tự | Sequence | Thứ tự hiển thị của kho. | Chuẩn Odoo |
| Mua để tái cung ứng | Buy to Resupply | Cho phép mua hàng để tái cung ứng. | Chuẩn Odoo |
| Cho phép xuất nhập khẩu | Enable Foreign Import/Export | Cho phép nhập khẩu để tái cung ứng. | Tùy chỉnh Xboss |
| Quy tắc nhập khẩu | Foreign Import rule | - | Tùy chỉnh Xboss |
| Quy tắc MTO nhập khẩu | Foreign MTO rule | Quy tắc lấy hàng khi nhập khẩu. | Tùy chỉnh Xboss |
| Nhập khẩu - địa điểm thông quan | Import - Custom Location | Vị trí thông quan hàng nhập khẩu. | Tùy chỉnh Xboss |
| Xuất khẩu - địa điểm thông quan | Export - Custom Location | Vị trí thông quan hàng xuất khẩu. | Tùy chỉnh Xboss |
| Kiểu nhập khẩu | Foreign Import Type | Kiểu nhập khẩu. | Tùy chỉnh Xboss |
| Kiểu thông quan hàng nhập khẩu | Import Customs Clearance | Kiểu thông quan hàng nhập khẩu. | Tùy chỉnh Xboss |
| Kiểu thông quan hàng xuất khẩu | Export Customs Clearance | Kiểu thông quan hàng xuất khẩu. | Tùy chỉnh Xboss |
| Kiểu xuất khẩu | Foreign Export Type | Kiểu xuất khẩu. | Tùy chỉnh Xboss |
| Tuyến nhập khẩu | Import Route | Tuyến đường nhập khẩu. | Tùy chỉnh Xboss |
| Tuyến xuất khẩu | Export Route | Tuyến đường xuất khẩu. | Tùy chỉnh Xboss |
| Định giá tồn kho | Inventory Valuation | Phương thức định giá tồn kho. | Tùy chỉnh Xboss |
| Phương pháp giá vốn | Costing Method | Standard Price: The products are valued at their standard cost defined on the product.         Average Cost (AVCO): The products are valued at weighted average cost.         First In First Out (FIFO): The products are valued supposing those that enter the company first will also leave it first. | Tùy chỉnh Xboss |
| Sổ nhật ký kho | Stock Journal | Sổ nhật ký định giá tồn kho. | Tùy chỉnh Xboss |
| Tài khoản định giá tồn kho | Stock Valuation Account | Tài khoản định giá tồn kho. | Tùy chỉnh Xboss |
| Inter-Warehouse Transfer | Inter-Warehouse Transfer | Quy trình chuyển kho nội bộ. | Tùy chỉnh Xboss |
| Internal Receipt | Internal Receipt | Kiểu nhận hàng nội bộ. | Tùy chỉnh Xboss |
| Internal Delivery | Internal Delivery | Kiểu giao hàng nội bộ. | Tùy chỉnh Xboss |
| Inter-Warehouse Rule | Inter-Warehouse Rule | Quy tắc chuyển kho nội bộ. | Tùy chỉnh Xboss |
| Kiểu phân bổ tài sản | Asset Allocation Type | Chọn loại tài sản để xác định phương thức giao nhận. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Kho hàng | Người dùng nhập | mặc định _default_name | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Công ty | Hệ thống điền | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới | Luôn bắt buộc | Không sửa tay |
| Địa chỉ | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Vị trí chỉ xem | Người dùng nhập | gán thêm khi lưu mới | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Vị trí tồn kho | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Tên viết tắt | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Lô hàng đang nhập | Người dùng nhập | mặc định Nhận hàng trực tiếp (1 bước) | Luôn bắt buộc | Luôn sửa được |
| Lô hàng xuất đi | Người dùng nhập | mặc định Giao hàng trực tiếp (1 bước) | Luôn bắt buộc | Luôn sửa được |
| Vị trí nhập kho | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Vị trí kiểm soát chất lượng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Vị trí xuất kho | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Vị trí đóng gói | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Kiểu lấy hàng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Kiểu đóng gói | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Loại xuất hàng | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Loại | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Loại nội bộ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Tái cung ứng từ | Người dùng nhập | - | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Mua để tái cung ứng | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Cho phép xuất nhập khẩu | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Quy tắc nhập khẩu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Quy tắc MTO nhập khẩu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Nhập khẩu - địa điểm thông quan | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Xuất khẩu - địa điểm thông quan | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Kiểu nhập khẩu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Kiểu thông quan hàng nhập khẩu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Kiểu thông quan hàng xuất khẩu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Kiểu xuất khẩu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Tuyến nhập khẩu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Tuyến xuất khẩu | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Định giá tồn kho | Người dùng nhập | - | - | Luôn sửa được |
| Phương pháp giá vốn | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký kho | Người dùng nhập | - | Khi Định giá tồn kho là Tự động | Luôn sửa được |
| Tài khoản định giá tồn kho | Người dùng nhập | - | Khi Định giá tồn kho là Tự động | Luôn sửa được |
| Inter-Warehouse Transfer | Hệ thống điền | mặc định int_one_step; gán thêm khi lưu mới | - | Không sửa tay |
| Internal Receipt | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Internal Delivery | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Inter-Warehouse Rule | Người dùng nhập | - | - | Luôn sửa được |
| Kiểu phân bổ tài sản | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Lô hàng đang nhập:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhận hàng trực tiếp (1 bước) | Nhận hàng trực tiếp |
| Nhập hàng và lưu kho (2 bước) | Nhập hàng và lưu kho |
| Nhận hàng, kiểm tra chất lượng và lưu kho (3 bước) | - |

Giá trị của Lô hàng xuất đi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giao hàng trực tiếp (1 bước) | - |
| Xuất kho và giao hàng (2 bước) | - |
| Đóng gói, xuất hàng và giao hàng (3 bước) | - |

Giá trị của Định giá tồn kho:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thủ công | - |
| Tự động | - |
| Bán tự động | - |

Giá trị của Phương pháp giá vốn:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Giá tiêu chuẩn | - |
| Nhập trước Xuất trước (FIFO) | - |
| Giá Trung bình (AVCO) | - |
| Thực tế đích danh | - |

## Giá trị tự động điền

Lúc tạo mới:
- Kho hàng: mặc định _default_name
- Đang hoạt động: mặc định True
- Công ty: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới
- Địa chỉ: mặc định tính lúc tạo mới [Code]
- Lô hàng đang nhập: mặc định Nhận hàng trực tiếp (1 bước)
- Lô hàng xuất đi: mặc định Giao hàng trực tiếp (1 bước)
- Trình tự: mặc định 10
- Mua để tái cung ứng: mặc định True
- Inter-Warehouse Transfer: mặc định int_one_step; gán thêm khi lưu mới

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Công ty (gán thêm khi lưu mới), Inter-Warehouse Transfer (gán thêm khi lưu mới), Vị trí chỉ xem (gán thêm khi lưu mới), Cho phép xuất nhập khẩu (gán thêm khi lưu mới)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Routes | luôn hiện | - | Chuẩn Odoo | có |
| locations | luôn hiện | - | - | có |

#### Tạo mới
- Kích hoạt: ghi đè thao tác Tạo mới (tự động khi tạo mới)
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nhóm quyền người dùng để cấp quyền quản lý nhiều kho hoặc nhiều vị trí.
  2. Hệ thống xác định các bước nhận hàng và giao hàng dựa trên cấu hình mặc định.
  3. Hệ thống xác định mã định danh và các thuộc tính của vị trí kho (như vị trí nhập hàng, kiểm tra chất lượng, v.v.).
  4. Nếu có cấu hình cho phép nhập hàng để bổ sung, hệ thống sẽ kích hoạt các vị trí dành riêng cho khu vực hải quan nhập khẩu và xuất khẩu.
  5. Hệ thống tạo mới Kho.
  6. Hệ thống tạo mới các chuỗi số (sequences) và loại thao tác (picking types) cho Kho.
  7. Hệ thống tạo mới các quy trình (routes) và quy tắc bổ sung hàng (push/stock rules).
  8. Hệ thống cập nhật các quy trình toàn cầu với quy tắc cụ thể của Kho.
  9. Hệ thống tạo các quy trình lựa chọn để bổ sung hàng từ Kho này sang Kho khác.
  10. Nếu có đối tác được chỉ định, hệ thống cập nhật vị trí chuyển tiếp cho đối tác đó.
  11. Hệ thống cập nhật thuộc tính Kho cho các vị trí liên quan.
- Dữ liệu tự lấy: các bước nhận hàng và giao hàng lấy từ cấu hình mặc định; các bước nhập hàng bổ sung lấy từ cấu hình mặc lừa
- Kết quả: tạo mới Kho; sinh các chuỗi số, loại thao tác, quy trình và vị trí kho mới; cập nhật dữ liệu đối tác
- Tác động phụ: cập nhật dữ liệu đối tác; ghi chatter: không có
- Hoàn tác: không hoàn tác được

#### Routes
- Kích hoạt: nút Routes trên Kho
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách các tuyến đường mặc định từ hệ thống
  2. Hệ thống bổ sung các tuyến đường từ trường Tuyến đường nhập hàng/nhập khẩu
  3. Hệ thống bổ sung các tuyến đường từ quy tắc kho nội bộ
  4. Hệ thống hiển thị danh sách các tuyến đường trong cửa sổ mới
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hiển thị danh sách các tuyến đường; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "The name of the warehouse must be unique per company!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The short name of the warehouse must be unique per company!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Công ty | Không sửa tay |
| Vị trí chỉ xem | Khóa khi luôn khóa trên một số màn hình |
| Vị trí tồn kho | Khóa khi luôn khóa trên một số màn hình |
| Vị trí nhập kho | Khóa khi luôn khóa trên một số màn hình |
| Vị trí kiểm soát chất lượng | Khóa khi luôn khóa trên một số màn hình |
| Vị trí xuất kho | Khóa khi luôn khóa trên một số màn hình |
| Vị trí đóng gói | Khóa khi luôn khóa trên một số màn hình |
| Kiểu lấy hàng | Khóa khi luôn khóa trên một số màn hình |
| Kiểu đóng gói | Khóa khi luôn khóa trên một số màn hình |
| Loại xuất hàng | Khóa khi luôn khóa trên một số màn hình |
| Loại | Khóa khi luôn khóa trên một số màn hình |
| Loại nội bộ | Khóa khi luôn khóa trên một số màn hình |
| Quy tắc nhập khẩu | Khóa khi luôn khóa trên một số màn hình |
| Quy tắc MTO nhập khẩu | Khóa khi luôn khóa trên một số màn hình |
| Nhập khẩu - địa điểm thông quan | Khóa khi luôn khóa trên một số màn hình |
| Xuất khẩu - địa điểm thông quan | Khóa khi luôn khóa trên một số màn hình |
| Kiểu nhập khẩu | Khóa khi luôn khóa trên một số màn hình |
| Kiểu thông quan hàng nhập khẩu | Khóa khi luôn khóa trên một số màn hình |
| Kiểu thông quan hàng xuất khẩu | Khóa khi luôn khóa trên một số màn hình |
| Kiểu xuất khẩu | Khóa khi luôn khóa trên một số màn hình |
| Tuyến nhập khẩu | Khóa khi luôn khóa trên một số màn hình |
| Tuyến xuất khẩu | Khóa khi luôn khóa trên một số màn hình |
| Inter-Warehouse Transfer | Không sửa tay |
| Internal Receipt | Khóa khi luôn khóa trên một số màn hình |
| Internal Delivery | Khóa khi luôn khóa trên một số màn hình |

Chi tiết thêm/xóa:
- Hệ thống cho phép thêm mới khi trạng thái chưa xác định [?].
- Hệ thống cho phép xóa khi trạng thái chưa xác định [?].

Chi tiết xóa chứng từ:
- Hệ thống cho phép xóa chứng từ khi trạng thái chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Hệ thống tự động thực hiện các hành động sau khi có sự tác động vào dữ liệu:

Kho

Khi tạo hoặc cập nhật dữ liệu, hệ thống thực hiện các hành động sau:

*   Địa điểm kho: Hệ thống tạo hoặc cập nhật dữ liệu tại Địa điểm kho.
*   Quy tắc tồn kho: Hệ thống tạo hoặc cập nhật dữ liệu tại Quy tắc tồn kho.
*   Tuyến cung ứng tồn kho: Hệ thống tạo hoặc cập nhật dữ liệu tại Tuyến cung ứng tồn kho.
*   Liên hệ: Hệ thống cập nhật dữ liệu tại Liên hệ.
*   Thiết lập Cấu hình: Hệ thống cập nhật dữ liệu tại Thiết lập Cấu hình.

Các hành vi cụ thể chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Administrator | có | có | có | có |
| user | có | - | - | - |
| User | có | - | - | - |
| Administrator | có | - | - | - |
| User: Own Documents Only | có | - | - | - |

Mức tin cậy: [Code+View]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc đa công ty cho Kho hàng. Quyền truy cập được gộp từ các nhóm người dùng; quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các nhóm người dùng có quyền xem và chỉnh sửa Kho hàng tùy theo vai trò quản lý kho, mua hàng hoặc bán hàng. Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng được gán. Một số chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền như kiểm tra nhóm kho, tạo hoặc cập nhật trình tự và loại lấy hàng. Vai trò Quản lý kho có quyền Đọc, Ghi, Tạo và Xóa trên Kho hàng. Vai trò Nhân viên mua hàng, Nhân viên bán hàng và Quản lý mua hàng có quyền Đọc trên Kho hàng. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Tuyến tái cung ứng | Danh sách dòng con của chứng từ | Tuyến cung ứng tồn kho |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KHO-014 | ... | ... | Trung bình | ... | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_warehouse.md#chuỗi-hàm-và-ghi-đè) | ... |
| HT-KHO-015 | Hệ thống cho phép người dùng có quyền hệ thống truy cập vào dữ liệu kho hàng khi có sự hiện diện của biến ngữ cảnh cho phép hiển thị người dùng kho hàng. | Việc sử dụng quyền hệ thống chỉ diễn ra khi điều kiện ngữ cảnh được thỏa mãn. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_warehouse.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế có chủ đích. |
| HT-KHO-016 | Hệ thống cho phép người dùng có quyền quản trị hệ thống có thể xem được danh sách các kho hàng tại các công ty khác khi có sự hiện diện của cấu hình cho phép hiển thị. | Việc sử dụng quyền hệ thống giúp truy cập dữ liệu mà không bị giới hạn bởi quy trình phân quyền chuẩn của Odoo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_warehouse.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/kho_san_xuat/stock_warehouse.md](../../_tech/kho_san_xuat/stock_warehouse.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
