---
title: Nhóm sản phẩm
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: product.category
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Nhóm sản phẩm

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Danh mục sản phẩm
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn nút tạo mới, nhập thông tin bắt buộc, nhấn lưu để tạo bản ghi nhóm sản phẩm
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Hệ thống kiểm tra phương thức tính giá thành, mã ngắn, và xử lý thay đổi định giá khi lưu
- [Chặn chính](#quy-tắc-chặn): Không được tạo nhóm sản phẩm lặp lại, trùng tài khoản hoặc đặt loại BOQ là Gia công khi có đơn hàng thương mại
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nhóm sản phẩm: Tại sao không thể thay đổi mã ngắn của danh mục?
Cách hỏi khác: Tại sao hệ thống báo không cho sửa mã ngắn?
Hệ thống báo lỗi nếu danh mục này đã chứa sản phẩm.
Xem mục Nút bấm và chức năng.

#### Nhóm sản phẩm: Hệ thống báo lỗi gì khi cố tạo danh mục trùng lặp?
Cách hỏi khác: Làm sao để tránh lỗi danh mục trùng?
Hệ thống báo lỗi "You cannot create recursive categories." khi người dùng cố tạo các nhóm sản phẩm lặp lại (đệ quy).
Xem mục Sửa và xóa theo trạng thái.

#### Nhóm sản phẩm: Tại sao không thể lưu thay đổi khi tài khoản Nhập kho và Xuất kho trùng với tài khoản Định giá tồn kho?
Cách hỏi khác: Lỗi tài khoản trùng nhau là gì?
Hệ thống báo lỗi "The Stock Input and/or Output accounts cannot be the same as the Stock Valuation account."
Xem mục Quy tắc chặn.

#### Nhóm sản phẩm: Bấm nút lưu khi thay đổi phương thức tính giá thành Specific Identification thì hệ thống làm gì?
Cách hỏi khác: Quy trình kiểm tra khi đổi phương thức tính giá?
Hệ thống kiểm tra xem có sản phẩm nào thuộc danh mục này nhưng không bật theo dõi theo lô/số series hay không và kiểm tra xem có sản phẩm nào đang có số lượng tồn kho lớn hơn 0 hay không.
Nếu có sản phẩm tồn kho, hệ thống báo lỗi và hướng dẫn các bước xử lý gồm: đặt định giá là Manual, dùng Inventory Adjustment đưa tồn kho về 0, thay đổi phương thức tính giá, sau đó tạo lại tồn kho.
Xem mục Nút bấm và chức năng.

#### Nhóm sản phẩm: Hệ thống tự động tạo gì khi tạo mới nhóm sản phẩm?
Cách hỏi khác: Mã trình tự được tạo như thế nào?
Hệ thống kiểm tra nếu dữ liệu không có mã trình tự và có mã loại thì hệ thống tự động tạo mã trình tự mới.
Xem mục Nút bấm và chức năng.

#### Nhóm sản phẩm: Tại sao không thể đổi mã ngắn của danh mục?
Cách hỏi khác: Tại sao không cho đổi mã ngắn?
Hệ thống không cho phép thay đổi mã ngắn nếu danh mục đó đã có sản phẩm. Xem mục Nút bấm và chức năng.

#### Nhóm sản phẩm: Các trường nào được tự động điền khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo mới là gì?
Hệ thống tự động điền các trường sau: Hoạt động mặc định là True; Dự trữ kiện hàng mặc định là Dự trữ một phần kiện hàng; Phương pháp giá vốn mặc định là Chi phí trung bình (AVCO); Nhóm bảo trì mặc định lấy từ cấu hình; Được sử dụng bởi mặc định là Nhân viên. Xem mục Giá trị tự động điền.

#### Nhóm sản phẩm: Hệ thống kiểm tra gì khi thay đổi phương thức tính giá thành Specific Identification?
Cách hỏi khác: Kiểm tra gì khi đổi sang Specific Identification?
Hệ thống kiểm tra xem có sản phẩm nào thuộc loại sản phẩm và thuộc danh mục này nhưng không bật theo dõi theo lô/số series hay không. Hệ thống cũng kiểm tra xem có sản phẩm nào thuộc danh mục này đang có số lượng tồn kho lớn hơn 0 hay không. Xem mục Nút bấm và chức năng.

#### Nhóm sản phẩm: Ai có quyền quản lý danh mục sản phẩm?
Cách hỏi khác: Ai được quyền chỉnh sửa danh mục?
Các nhóm người dùng Quản lý bán hàng, Quản lý kho, Quản lý mua hàng và Quản lý kế toán đều có quyền Đọc, Ghi, Tạo và Xóa trên danh mục sản phẩm. Nhóm Người dùng hệ thống có quyền cao nhất bao gồm các quyền quản trị và làm sạch dữ liệu. Xem mục Phân quyền.

#### Nhóm sản phẩm: Khi cập nhật Nhóm sản phẩm, hệ thống có tác động đến phân hệ nào?
Cách hỏi khác: Cập nhật Nhóm sản phẩm có ảnh hưởng đến kế toán không?
Hệ thống tạo hoặc ghi dữ liệu vào Bút toán hoặc hóa đơn khi thực hiện cập nhật thông tin trên Nhóm sản phẩm. Bút toán Nợ/Có được ghi theo trường cấu hình. Hệ thống cũng tạo hoặc ghi dữ liệu vào Chứng từ khác. Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Kho ‣ Cấu hình ‣ Sản phẩm ‣ Danh mục.

Các danh mục cần khai báo trước bao gồm:
*   Danh mục chính
*   Quy tắc sinh mã
*   TK doanh thu
*   TK chi phí
*   Bắt buộc tiến hành chiến lược xuất kho
*   Sổ nhật ký tồn kho
*   Tài khoản nhập kho
*   Tài khoản xuất kho
*   Tài khoản định giá tồn kho
*   Tài khoản Hoàn tiền Doanh thu
*   Tài khoản hoàn tiền
*   Nhóm thiết bị mặc định
*   Nhóm bảo trì
*   Kỹ thuật viên
*   Tài khoản chênh lệch giá
*   Loại giao nhận vật tư

Số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Xem danh sách sản phẩm thông qua nút %d.
2. Xem quy tắc cất giữ qua nút Putaway Rules.
3. Xem các vị trí qua nút locations.

## Hướng dẫn thao tác

1. Chọn nút %d để bắt đầu tạo mới.
2. Nhập thông tin vào các trường bắt buộc: Tên, Định giá tồn kho, Phương pháp giá vốn, Được sử dụng bởi.
3. Nhấn nút lưu để hoàn tất.
Kết quả: Hệ thống tạo mới bản ghi nhóm sản phẩm với các thông tin đã nhập.

### Cấu hình quy tắc lưu kho
1. Chọn nút Putaway Rules để thiết lập quy tắc lưu kho.
2. Nhập các thông tin cần thiết vào các trường tương ứng.
Kết quả: Quy tắc lưu kho được thiết lập cho nhóm sản phẩm.

### Quản lý vị trí
1. Chọn nút locations để quản lý các vị trí liên quan.
Kết quả: Hệ thống hiển thị hoặc cho phép thao tác với các vị trí lưu trữ.

## Kịch bản minh họa

Kịch bản này mô tả việc thay đổi phương thức tính giá thành cho một danh mục sản phẩm sang "Specific Identification".

1. Người dùng chọn danh mục sản phẩm và thay đổi phương thức tính giá thành.
2. Hệ thống kiểm tra các điều kiện sau:
   - Kiểm tra sản phẩm thuộc danh mục này có bật theo dõi theo lô/số series hay không. Nếu không bật, hệ thống báo lỗi: "Tracking by a lot/serial number must be applied for product '[tên sản phẩm]' that belongs to category '[tên danh mục]'!".
   - Kiểm tra sản phẩm thuộc danh mục này có số lượng tồn kho lớn hơn 0 hay không. Nếu có, hệ thống báo lỗi: "You cannot change costing method of product category '[tên danh mục]' to 'Specific Identification'. Because quantity of product '[tên sản phẩm]' still in stock. Please follow the instructions below: 1. Set inventory valuation as Manual in this product category to avoid recording your inventory valuation in your accounting books. 2. Using the inventory adjustment to set product quantity to zero before changing. 3. Changing costing method to 'Specific Identification'. 4. Using the inventory adjustment to recreate product quantity. 5. Set inventory valuation as Automated in this product category if you need."
3. Nếu các điều kiện được thỏa mãn, hệ thống thực hiện:
   - Làm trống và bổ sung tồn kho cho các sản phẩm bị ảnh hưởng.
   - Tạo các bản ghi định giá tồn kho mới.
   - Tạo bút toán điều chỉnh tương ứng nếu định giá là "real-time".
4. Bút toán được ghi nhận với các tài khoản Nợ/Có lấy từ trường cấu hình.

> **Lưu ý:** Hệ thống không cho phép thay đổi mã ngắn của danh mục nếu danh mục đó đã chứa sản phẩm.

### Kịch bản tạo mới Nhóm sản phẩm

Kịch bản này mô tả quá trình hệ thống tự động tạo mã trình tự khi tạo mới Nhóm sản phẩm.

1. Người dùng tạo mới Nhóm sản phẩm với dữ liệu gồm mã loại và không có mã trình tự.
2. Hệ thống tự động tạo mã trình tự mới dựa trên dữ liệu từ hệ thống.
3. Hệ thống cập nhật mã trình tự vào bản ghi.
4. Nhóm sản phẩm được sinh ra ở trạng thái chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (29 trường); 6 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên danh mục sản phẩm | Chuẩn Odoo |
| Danh mục chính | Parent Category | Danh mục chính của nhóm sản phẩm | Chuẩn Odoo |
| SL sản phẩm | # Products | Số lượng sản phẩm thuộc danh mục này | Chuẩn Odoo |
| Automated Sequence | Automated Sequence | Tự động tạo mã sản phẩm cho sản phẩm trong danh mục | Tùy chỉnh Xboss |
| Short Code | Short Code | Tiền tố mã sản phẩm cho danh mục này | Tùy chỉnh Xboss |
| Quy tắc sinh mã | Code Generate Rule | Quy tắc đánh số cho sản phẩm trong danh mục | Tùy chỉnh Xboss |
| Hoạt động | Active | Trạng thái hoạt động của danh mục | Tùy chỉnh Xboss |
| TK doanh thu | Income Account | Tài khoản doanh thu khi xác nhận hóa đơn khách hàng | Chuẩn bị ghi đè |
| TK chi phí | Expense Account | Tài khoản chi phí khi xác nhận hóa đơn nhà cung cấp | Chuẩn bị ghi đè |
| Tuyến cung ứng | Routes | Các tuyến cung ứng cho danh mục này | Chuẩn Odoo |
| Bắt buộc tiến hành chiến lược xuất kho | Force Removal Strategy | Chiến lược xuất kho bắt buộc cho danh mục | Chuẩn Odoo |
| Tổng tuyến cung ứng | Total routes | Tổng các tuyến cung ứng | Chuẩn Odoo |
| Dự trữ kiện hàng | Reserve Packagings | Phương thức dự trữ kiện hàng | Chuẩn Odoo |
| Định giá tồn kho | Inventory Valuation | Phương thức định giá tồn kho | Chuẩn bị ghi đè |
| Phương pháp giá vốn | Costing Method | Phương pháp tính giá vốn | Chuẩn bị ghi đè |
| Sổ nhật ký tồn kho | Stock Journal | Sổ nhật ký cho định giá tồn kho tự động | Chuẩn Odoo |
| Tài khoản nhập kho | Stock Input Account | Tài khoản mặc định cho nhập kho | Chuẩn Odoo |
| Tài khoản xuất kho | Stock Output Account | Tài khoản mặc định cho xuất kho | Chuẩn Odoo |
| Tài khoản định giá tồn kho | Stock Valuation Account | Tài khoản giữ giá trị sản phẩm | Chuẩn Odoo |
| Allow Negative Stock | Allow Negative Stock | Cho phép tồn kho âm cho sản phẩm trong danh mục | Tùy chỉnh Xboss |
| Tài khoản Hoàn tiền Doanh thu | Income Refund Account | Tài khoản hoàn tiền doanh thu | Tùy chỉnh Xboss |
| Tài khoản hoàn tiền | Expense Refund Account | Tài khoản hoàn tiền chi phí | Tùy chỉnh Xboss |
| Nhóm thiết bị mặc định | Default Equipment Category | Nhóm thiết bị mặc định khi tạo từ phiếu nhập | Tùy chỉnh Xboss |
| Nhóm bảo trì | Maintenance Team | Nhập nhóm bảo trì mặc định cho thiết bị | Tùy chỉnh Xboss |
| Kỹ thuật viên | Technician | Kỹ thuật viên mặc định cho danh mục | Tùy chỉnh Xboss |
| Được sử dụng bởi | Used By | Người sử dụng thiết bị | Tùy chỉnh Xboss |
| Tài khoản chênh lệch giá | Price Difference Account | Tài khoản chênh lệch giá mua và giá kế toán | Chuẩn Odoo |
| Loại giao nhận vật tư | Material delivery type | Loại giao nhận vật tư cho danh mục | Tùy chỉnh Xboss |
| BOQ Type | BOQ Type | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Danh mục chính | Người dùng nhập | - | - | Luôn sửa được |
| SL sản phẩm | Tự tính | tự tính | - | Luôn sửa được |
| Automated Sequence | Người dùng nhập | - | - | Luôn sửa được |
| Short Code | Người dùng nhập | - | Khi Automated Sequence | Luôn sửa được |
| Quy tắc sinh mã | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| TK doanh thu | Người dùng nhập | - | - | Luôn sửa được |
| TK chi phí | Người dùng nhập | - | - | Luôn sửa được |
| Tuyến cung ứng | Người dùng nhập | - | - | Luôn sửa được |
| Bắt buộc tiến hành chiến lược xuất kho | Người dùng nhập | - | - | Luôn sửa được |
| Tổng tuyến cung ứng | Tự tính | tự tính | - | Không sửa tay (tự tính hoặc tự lấy) |
| Dự trữ kiện hàng | Người dùng nhập | mặc định Dự trữ một phần kiện hàng | - | Luôn sửa được |
| Định giá tồn kho | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Phương pháp giá vốn | Người dùng nhập | mặc định Chi phí trung bình (AVCO) | Luôn bắt buộc | Luôn sửa được |
| Sổ nhật ký tồn kho | Người dùng nhập | - | Khi Định giá tồn kho là Tự động | Luôn sửa được |
| Tài khoản nhập kho | Người dùng nhập | - | Khi Định giá tồn kho là Tự động | Luôn sửa được |
| Tài khoản xuất kho | Người dùng nhập | - | Khi Định giá tồn kho là Tự động | Luôn sửa được |
| Tài khoản định giá tồn kho | Người dùng nhập | - | Khi Định giá tồn kho là Tự động | Luôn sửa được |
| Allow Negative Stock | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản Hoàn tiền Doanh thu | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản hoàn tiền | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm thiết bị mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm bảo trì | Người dùng nhập | mặc định _get_default_maintenance_team | - | Luôn sửa được |
| Kỹ thuật viên | Người dùng nhập | - | - | Luôn sửa được |
| Được sử dụng bởi | Người dùng nhập | mặc định Nhân viên | Luôn bắt buộc | Luôn sửa được |
| Tài khoản chênh lệch giá | Người dùng nhập | - | - | Luôn sửa được |
| Loại giao nhận vật tư | Người dùng nhập | - | - | Luôn sửa được |
| BOQ Type | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Dự trữ kiện hàng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chỉ dự trữ toàn bộ kiện hàng | - |
| Dự trữ một phần kiện hàng | - |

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
| Nhập trước xuất trước (FIFO) | - |
| Chi phí trung bình (AVCO) | - |
| Thực tế đích danh | - |

Giá trị của Được sử dụng bởi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phòng ban | - |
| Nhân viên | - |
| Khác | - |

Giá trị của BOQ Type:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Machinery / Equipment | - |
| Worker / Resource | Worker / Resource |
| Work Cost Package | - |
| Subcontract | - |

## Giá trị tự động điền

Lúc tạo mới:
- Hoạt động: mặc định True
- Dự trữ kiện hàng: mặc định Dự trữ một phần kiện hàng
- Phương pháp giá vốn: mặc định Chi phí trung bình (AVCO)
- Nhóm bảo trì: mặc định _get_default_maintenance_team
- Được sử dụng bởi: mặc định Nhân viên

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Quy tắc sinh mã (gán thêm khi lưu mới), Tên đầy đủ

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| %(product_template_action_all)d | luôn hiện | - | - | có |
| Putaway Rules | luôn hiện | stock multi locations | - | có |
| locations | luôn hiện | - | - | có |

- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Kiểm tra nếu thay đổi phương thức tính giá thành "Specific Identification":
     - Kiểm tra xem có sản phẩm nào thuộc loại sản phẩm và thuộc danh mục này nhưng không bật theo dõi theo lô/số series hay không. Nếu có, hệ thống báo "Tracking by a lot/serial number must be applied for product '[tên sản phẩm]' that belongs to category '[tên danh mục]'!"
     - Kiểm tra xem có sản phẩm nào thuộc danh mục này đang có số lượng tồn kho lớn hơn 0 hay không. Nếu có, hệ thống báo "You cannot change costing method of product category '[tên danh mục]' to 'Specific Identification'. Because quantity of product '[tên sản phẩm]' still in stock. Please follow the instructions below: 1. Set inventory valuation as Manual in this product category to avoid recording your inventory valuation in your accounting books. 2. Using the inventory adjustment to set product quantity to zero before changing. 3. Changing costing method to 'Specific Identification'. 4. Using the inventory adjustment to recreate product quantity. 5. Set inventory valuation as Automated in this product category if you need."
  2. Kiểm tra mã ngắn (short code) của danh mục:
     - Nếu danh mục đã có mã ngắn và người dùng thay đổi mã ngắn mới, hệ thống kiểm tra xem danh mục này đã có sản phẩm nào hay chưa. Nếu đã có sản phẩm, hệ thống báo "This category already contains product items, therefore you cannot modify its short code"
     - Nếu chưa có sản phẩm, hệ thống cập nhật mã ngắn mới và cập nhật tên danh mục thành "[mã ngắn mới] Sequence"
  3. Kiểm tra và xử lý thay đổi phương thức tính giá và định giá:
     - Nếu thay đổi phương thức tính giá hoặc định giá, hệ thống thực hiện làm trống và bổ sung tồn kho cho các sản phẩm bị ảnh hưởng.
     - Hệ thống tạo các bản ghi định giá tồn kho mới và tạo bút toán điều chỉnh tương ứng nếu định giá là "real-time".
- Dữ liệu tự lấy: không có
- Kết quả: cập nhật các trường thay đổi; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu dữ liệu không có mã trình tự và có mã loại thì hệ thống tự động tạo mã trình tự mới.
- Dữ liệu tự lấy: Mã trình tự lấy từ hệ thống
- Kết quả: Mã trình tự được cập nhật; sinh Nhóm sản phẩm ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi BOQ Type | "Cannot set BOQ Type to Subcontract: products in this category are used on commercial sales orders." | [?] |
| Lưu thay đổi BOQ Type | "Cannot set BOQ Type to Subcontract: products in this category are used on commercial purchase orders." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Short Code must be unique!" | [?] |
| Lưu thay đổi Danh mục chính | "You cannot create recursive categories." | [?] |
| Lưu | "You cannot delete this product category, it is the default generic category." | [?] |
| Lưu | "You cannot delete the %s product category." | [?] |
| Lưu thay đổi Lambda self: tuple(self. get stock account property field names() + ['property valuation']) | "The Stock Input and/or Output accounts cannot be the same as the Stock Valuation account." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tổng tuyến cung ứng | - | Không sửa tay (tự tính hoặc tự lấy) |

Thêm mới
Người dùng có thể thêm mới khi không có lỗi xảy ra từ các kiểm tra sau:
*   Không được tạo các nhóm sản phẩm lặp lại (đệ quy).
*   Tài khoản Nhập kho và/hoặc Xuất kho không được trùng với tài khoản Định giá tồn kho.
*   Không thể đặt Loại BOQ là Gia công nếu sản phẩm trong nhóm này được sử dụng cho đơn hàng bán thương mại.
*   Không thể đặt Loại BOQ là Gia công nếu sản phẩm trong nhóm này được sử dụng cho đơn hàng mua thương mại.

Xóa
Chưa xác định [?] trạng thái cho phép xóa chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi cập nhật thông tin trên Nhóm sản phẩm, hệ thống thực hiện các hành động sau:

Bút toán hoặc hóa đơn
Hệ thống tạo hoặc ghi dữ liệu vào Bút toán hoặc hóa đơn khi thực hiện cập nhật thông tin trên Nhóm sản phẩm.
Bút toán Nợ/Có được ghi theo trường cấu hình.

Chứng từ khác
Hệ thống tạo hoặc ghi dữ liệu vào Chứng từ khác khi thực hiện tạo hoặc cập nhật thông tin trên Nhóm sản phẩm.

Chưa xác định [?] các loại chứng từ cụ thể, trạng thái hoặc các phân hệ liên quan như kế toán, kho, dự án, lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Settings | có | có | có | có |
| Administrator | có | có | có | có |
| Administrator | có | có | có | có |
| Show Full Accounting Features | có | có | có | - |
| Billing Administrator | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và quy tắc lọc theo công ty trên mẫu dữ liệu này. Quyền truy cập được gộp từ các nhóm người dùng; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các nhóm người dùng cụ thể như Quản lý bán hàng, Quản lý kho, Quản lý mua hàng và Quản lý kế toán đều có quyền Đọc, Ghi, Tạo và Xóa trên danh mục sản phẩm. Nhóm Người dùng hệ thống có quyền cao nhất bao gồm các quyền quản trị và làm sạch dữ liệu. Hệ thống ẩn nút Quy tắc cất hàng đối với các nhóm không được cấp quyền. Một số chức năng thực thi vượt phân quyền để đảm bảo vận hành hệ thống như Tạo, Ghi, Tìm kiếm tổng số tuyến đường và Lấy mặc định nhóm bảo trì. Vai trò cụ thể của từng nhóm người dùng chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Danh mục phụ | Danh sách dòng con của chứng từ | Nhóm sản phẩm |
| Quy tắc lưu kho | Danh sách dòng con của chứng từ | Quy tắc lưu kho |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-009 | Hệ thống tự động gán mã số thứ tự cho Danh mục sản phẩm khi người dùng tạo mới nếu mã số thứ tự chưa được cung cấp và đã có mã định danh. | Đảm bảo tính liên tục của mã số thứ tự trong quy trình tạo danh mục. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/product_category.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn để phục vụ quy trình nghiệp vụ. |
| HT-MD-010 | Hệ thống sử dụng quyền hệ thống để tạo mã định danh cho danh mục sản phẩm khi mã ngắn của danh mục được cập nhật. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/product_category.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic nghiệp vụ của Xboss. |
| HT-MD-011 | Hệ thống sử dụng quyền hệ thống để lấy thông tin đội bảo trì mặc định từ cấu hình hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/product_category.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-MD-012 | Trường Mã quy tắc tạo mã không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ phục vụ việc tạo mã tự động. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/product_category.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/master_data/product_category.md](../../_tech/master_data/product_category.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
