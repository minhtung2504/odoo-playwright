---
title: Địa điểm kho
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: stock.location
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Địa điểm kho

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Địa điểm kho là nơi lưu trữ sản phẩm trong hệ thống quản lý kho.
- [Ai thao tác](#phân-quyền): Người dùng quản lý địa điểm lưu trữ và xem tồn kho hiện tại.
- [Quy trình](#quy-trình): Người dùng chọn nút Putaway Rules để xem quy tắc cất hàng và nút Current Stock để xem tồn lộc.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Putaway Rules và Current Stock
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi vị trí bổ sung, vị trí chính hoặc kiểu địa điểm nếu tồn tại địa điểm cha hoặc con khác.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Địa điểm kho: Tại sao không thể thiết lập địa điểm làm vị trí phế phẩm?
Cách hỏi khác: Tại sao không cho đặt làm vị trí phế phẩm; Tại sao không thiết lập vị trí phế phẩm?
Hệ thống không cho phép thiết lập một địa điểm làm địa điểm loại bỏ khi địa điểm đó đang được gán làm địa điểm đích cho loại hoạt động sản xuất. Xem mục Sửa và xóa theo trạng thái.

#### Địa điểm kho: Tại sao không thể thay đổi công ty của địa điểm?
Cách hỏi khác: Tại sao không cho đổi công ty; Tại sao không thay đổi công ty?
Hệ thống không cho phép thay đổi công ty của địa điểm. Xem mục Sửa và xóa theo trạng thái.

#### Địa điểm kho: Tại sao không thể lưu trữ địa điểm khi đang được sử dụng bởi kho?
Cách hỏi khác: Tại sao không cho lưu địa điểm khi đang dùng; Tại sao không lưu được địa điểm?
Hệ thống không cho phép lưu trữ địa điểm nếu địa điểm đó đang được sử dụng bởi kho. Xem mục Sửa và xóa theo trạng thái.

#### Địa điểm kho: Tại sao không thể xóa địa điểm khi đang được sử dụng bởi kho?
Cách hỏi khác: Tại sao không cho xóa địa điểm; Tại sao không xóa được địa điểm?
H hệ thống không cho phép xóa hoặc lưu trữ địa điểm nếu địa điểm đó đang được sử dụng bởi kho. Xem mục Sửa và xóa theo trạng thái.

#### Địa điểm kho: Tại sao không thể lưu thay đổi Vị trí bổ sung hàng, Vị trí chính, Kiểu địa điểm?
Cách hỏi khác: Tại sao không lưu được vị trí bổ sung; Tại sao không lưu được kiểu địa điểm?
Hệ thống báo lỗi "Another parent/sub replenish location %s exists, if you wish to change it, uncheck it first". Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Địa điểm kho: Tại sao không thể lưu mã vạch trùng lặp?
Cách hỏi khác: Tại sao mã vạch không được trùng; Tại sao không lưu được mã vạch?
Hệ thống báo lỗi "The barcode for a location must be unique per company!". Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Địa điểm kho: Tại sao không thể nhập tần suất kiểm kho là số âm?
Cách hỏi khác: Tại sao không cho nhập tần suất âm; Tại sao không lưu được tần suất kiểm kho?
Hệ thống báo lỗi "The inventory frequency (days) for a location must be non-negative". Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.

#### Địa điểm kho: Khi đổi Kiểu địa điểm thì trường nào thay đổi?
Cách hỏi khác: Đổi kiểu địa điểm thì hệ thống điền gì?; Trường nào tự động cập nhật khi đổi kiểu địa điểm?
Hệ thống tự điền trường Là một vị trí phế phẩm? khi người dùng thay đổi Kiểu địa điểm. Xem mục Giá trị tự động điền.

#### Địa điểm kho: Có thể sửa đổi công ty của địa điểm không?
Cách hỏi khác: Có cho phép đổi công ty của địa điểm không?; Sửa công ty của địa điểm được không?
Hệ thống không cho phép thay đổi công ty của địa điểm. Xem mục Sửa và xóa theo trạng thái.

#### Địa điểm kho: Tại sao không thể đổi mục đích sử dụng thành Xem?
Cách hỏi khác: Tại sao không cho đổi mục đích sử dụng thành Xem?; Lỗi không cho đổi mục đích sử dụng thành Xem.
Hệ thống không cho phép thay đổi mục đích sử dụng thành Xem nếu địa điểm đang chứa sản phẩm. Xem mục Sửa và xóa theo trạng thái.

#### Địa điểm kho: Ai có quyền xem, tạo, chỉnh sửa và xóa mẫu dữ liệu này?
Cách hỏi khác: Ai có quyền quản trị địa điểm kho?; Phân quyền cho địa điểm kho.
Vai trò Quản trị viên kho có quyền xem, tạo, chỉnh sửa và xóa mẫu dữ liệu. Xem mục Phân quyền.

#### Địa điểm kho: Báo cáo Location Barcode lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu của báo cáo Location Barcode?; Báo cáo này lấy dữ liệu từ đâu?
Báo cáo lấy dữ liệu từ các bản ghi Địa điểm kho. Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu: Inventory ‣ Configuration ‣ Warehouse Management ‣ Locations.

Các danh mục cần khai báo trước bao gồm:
- Vị trí chính
- Công ty
- Chiến lược xuất kho
- Kho hàng
- Danh mục lưu kho
- Tài khoản định giá tồn kho (Đang nhập)
- Tài khoản định giá tồn kho (Đang xuất)
- Cơ quan hải quan
- Tài khoản định giá

Các tham số cần bật: chưa xác định [?].

Cách cấp số chứng từ: không có.

## Quy trình

Địa điểm kho không có trường trạng thái.

### Quy trình xử lý
Các bước chính của chức năng:
1. Xem quy tắc cất hàng tại nút Putaway Rules.
2. Xem tồn kho hiện tại tại nút Current Stock.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn nút Putaway Rules.
2. Nhập thông tin vào các trường bắt buộc:
   - Tên vị trí
   - Kiểu địa điểm
3. Hệ thống lưu thông tin địa điểm kho.

Kết quả: Địa điểm kho mới được tạo trong hệ thống.

### Xem tồn kho hiện tại
1. Chọn nút Current Stock.
2. Hệ thống hiển thị thông tin tồn kho hiện tại.

Kết quả: Người dùng xem được số liệu tồn kho.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xem quy tắc cất hàng
Người dùng xem quy tắc cất hàng tại nút Putaway Rules. Hệ thống hiển thị các quy tắc hiện có.
Người dùng xem tồn kho hiện tại tại nút Current Stock. Hệ thống hiển thị số lượng tồn kho hiện tại.
Chưa xác định [?] các trạng thái của Địa điểm kho và các bước xử lý cụ thể sau khi xem quy tắc.
Chưa xác định [?] các trường hệ thống tự điền và các chứng từ được sinh trong kịch bản này.
Chưa xác diện [?] các bút toán Nợ/Có phát sinh.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (24 trường); 14 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên vị trí | Location Name | Tên vị trí | Chuẩn Odoo |
| Tên vị trí đầy đủ | Full Location Name | - | Chuẩn Odoo |
| Đang hoạt động | Active | By unchecking the active field, you may hide a location without deleting it. | Chuẩn Odoo |
| Kiểu địa điểm | Location Type | * Vendor Location: Virtual location representing the source location for products coming from your vendors * View: Virtual location used to create a hierarchical structures for your warehouse, aggregating its child locations ; can't directly contain products * Internal Location: Physical locations inside your own warehouses, * Customer Location: Virtual location representing the destination location for products sent to your customers * Inventory Loss: Virtual location serving as counterpart for inventory operations used to correct stock levels (Physical inventories) * Production: Virtual counterpart location for production operations: this location consumes the components and produces finished products * Transit Location: Counterpart location that should be used in inter-company or inter-warehouses operations | Chuẩn bị ghi đè |
| Vị trí chính | Parent Location | The parent location that includes this location. Example : The 'Dispatch Zone' is the 'Gate 1' parent location. | Chuẩn Odoo |
| Thông tin bổ sung | Additional Information | - | Chuẩn Odoo |
| Công ty | Company | Let this field empty if this location is shared between companies | Chuẩn Odoo |
| Là một vị trí phế phẩm? | Is a Scrap Location? | Check this box to allow using this location to put scrapped/damaged goods. | Chuẩn Odoo |
| Là một vị trí trả hàng? | Is a Return Location? | Check this box to allow using this location as a return location. | Chuẩn Odoo |
| Vị trí bổ sung hàng | Replenish Location | Activate this function to get all quantities to replenish at this particular location | Chuẩn Odoo |
| Chiến lược xuất kho | Removal Strategy | Defines the default method used for suggesting the exact location (shelf) where to take the products from, which lot etc. for this location. This method can be enforced at the product category level, and a fallback is made on the parent locations if none is set here.  FIFO: products/lots that were stocked first will be moved out first. LIFO: products/lots that were stocked last will be moved out first. Closet location: products/lots closest to the target location will be moved out first. FEFO: products/lots with the closest removal date will be moved out first (the availability of this method depends on the "Expiration Dates" setting). | Chuẩn Odoo |
| Tần suất kiểm kho (ngày) | Inventory Frequency (Days) | When different than 0, inventory count date for products stored at this location will be automatically set at the defined frequency. | Chuẩn Odoo |
| Đợt kiểm kho có hiệu lực gần nhất | Last Effective Inventory | Date of the last inventory at this location. | Chuẩn Odoo |
| Lần kiểm kho dự kiến tiếp theo | Next Expected Inventory | Date for next planned inventory based on cyclic schedule. | Chuẩn Odoo |
| Kho hàng | Warehouse | The warehouse to which this location belongs | Chuẩn bị ghi đè |
| Danh mục lưu kho | Storage Category | - | Chuẩn Odoo |
| Tài khoản định giá tồn kho (Đang nhập) | Stock Valuation Account (Incoming) | Used for real-time inventory valuation. When set on a virtual location (non internal type), this account will be used to hold the value of products being moved from an internal location into this location, instead of the generic Stock Output Account set on the product. This has no effect for internal locations. | Chuẩn Odoo |
| Tài khoản định giá tồn kho (Đang xuất) | Stock Valuation Account (Outgoing) | Used for real-time inventory valuation. When set on a virtual location (non internal type), this account will be used to hold the value of products being moved out of this location and into an internal location, instead of the generic Stock Output Account set on the product. This has no effect for internal locations. | Chuẩn Odoo |
| Allow Negative Stock | Allow Negative Stock | Allow negative stock levels for the stockable products attached to this location. | Tùy chỉnh Xboss |
| Block Valuation Entry on Return | Block Valuation Entry on Return | - | Tùy chỉnh Xboss |
| Là một địa điểm thông quan | Is Customs Clearance Location | Check this to indicate the location is a customs clearance location | Tùy chỉnh Xboss |
| Cơ quan hải quan | Customs Authority | The customs authority at at this customs clearance location. Once specified, this will be used as default value for your new picking types related to this location. | Tùy chỉnh Xboss |
| Account Assets Conditions | Account Assets Conditions | Conditions for account assets based on stock location | Tùy chỉnh Xboss |
| Tài khoản định giá | Valuation Account | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên vị trí | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tên vị trí đầy đủ | Tự tính | tự tính từ Tên vị trí, Kiểu địa điểm (có lưu) | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Kiểu địa điểm | Người dùng nhập | mặc định Vị trí nội bộ | Luôn bắt buộc | Luôn sửa được |
| Vị trí chính | Người dùng nhập | - | - | Luôn sửa được |
| Thông tin bổ sung | Người dùng nhập | - | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Là một vị trí phế phẩm? | Người dùng nhập | mặc định False; điền khi đổi Kiểu địa điểm | - | Luôn sửa được |
| Là một vị trí trả hàng? | Người dùng nhập | - | - | Luôn sửa được |
| Vị trí bổ sung hàng | Tự tính | tự tính từ Kiểu địa điểm (có lưu) | - | Luôn sửa được |
| Chiến lược xuất kho | Người dùng nhập | - | - | Luôn sửa được |
| Tần suất kiểm kho (ngày) | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Đợt kiểm kho có hiệu lực gần nhất | Hệ thống điền | - | - | Không sửa tay |
| Lần kiểm kho dự kiến tiếp theo | Tự tính | tự tính từ Tần suất kiểm kho (ngày), Đợt kiểm kho có hiệu lực gần nhất, Kiểu địa điểm, Công ty (có lưu) | - | Luôn sửa được |
| Kho hàng | Tự tính | tự tính từ Chế độ xem kho hàng, Vị trí chính (có lưu) | - | Luôn sửa được |
| Danh mục lưu kho | Người dùng nhập | - | - | Khóa khi Kiểu địa điểm khác Vị trí nội bộ |
| Tài khoản định giá tồn kho (Đang nhập) | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản định giá tồn kho (Đang xuất) | Người dùng nhập | - | - | Luôn sửa được |
| Allow Negative Stock | Người dùng nhập | - | - | Luôn sửa được |
| Block Valuation Entry on Return | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Là một địa điểm thông quan | Người dùng nhập | - | - | Luôn sửa được |
| Cơ quan hải quan | Người dùng nhập | - | - | Luôn sửa được |
| Account Assets Conditions | Người dùng nhập | - | - | Luôn sửa được |
| Tài khoản định giá | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Kiểu địa điểm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Vị trí nhà cung cấp | - |
| Chế độ xem | - |
| Vị trí nội bộ | - |
| Vị trí khách hàng | - |
| Thất thoát tồn kho | - |
| Sản xuất | - |
| Vị trí trung chuyển | - |
| Phân bổ tài sản | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Kiểu địa điểm: mặc định Vị trí nội bộ
- Hành lang (X): mặc định 0
- Kệ (Y): mặc định 0
- Chiều cao (Z): mặc định 0
- Công ty: mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ
- Là một vị trí phế phẩm?: mặc định False; điền khi đổi Kiểu địa điểm
- Tần suất kiểm kho (ngày): mặc định 0
- Block Valuation Entry on Return: mặc định False
- Mã vạch: tự điền lúc tạo mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Kiểu địa điểm: hệ thống điền Là một vị trí phế phẩm?

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tên vị trí đầy đủ, Vị trí bổ sung hàng, Lần kiểm kho dự kiến tiếp theo, Kho hàng

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Putaway Rules | luôn hiện | stock multi locations | - | có |
| Current Stock | luôn hiện | - | - | có |



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Vị trí bổ sung hàng, Vị trí chính, Kiểu địa điểm | "Another parent/sub replenish location %s exists, if you wish to change it, uncheck it first" | [?] |
| Lưu thay đổi Là một vị trí phế phẩm? | "You cannot set a location as a scrap location when it assigned as a destination location for a manufacturing type operation." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The barcode for a location must be unique per company!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The inventory frequency (days) for a location must be non-negative" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Đợt kiểm kho có hiệu lực gần nhất | Không sửa tay |
| Danh mục lưu kho | Khóa khi Kiểu địa điểm khác Vị trí nội bộ |

Thêm và sửa
Người dùng có thể thêm hoặc sửa thông tin tùy thuộc vào trạng thái và điều kiện của dữ liệu hiện tại.
- Hệ thống kiểm tra sự tồn tại của địa điểm lưu kho cha hoặc con khi thay đổi địa điểm bổ sung.
- Hệ thống ngăn chặn thiết lập một địa điểm làm địa điểm loại bỏ khi địa điểm đó đang được gán làm địa điểm đích cho loại hoạt động sản xuất.
- Hệ thống không cho phép thay đổi công ty của địa điểm.
- Hệ thống không cho phép thay đổi mục đích sử dụng thành Xem nếu địa điểm đang chứa sản phẩm.
- Hệ thống không cho phép thay đổi loại địa điểm hoặc mục đích sử dụng làm địa điểm loại bỏ nếu có sản phẩm đang được giữ chỗ tại địa điểm đó.
- Hệ thống không cho phép lưu trữ địa điểm nếu địa điểm đó đang được sử dụng bởi kho.

Xóa
- Hệ thống không cho phép xóa hoặc lưu trữ địa điểm nếu địa điểm đó đang được sử dụng bởi kho.

> **Lưu ý:** Việc thay đổi địa điểm bổ sung yêu cầu người dùng bỏ chọn trước nếu địa điểm cha hoặc con khác đã tồn tại.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Location Barcode

Truy cập và quyền xem
Người dùng mở báo cáo từ menu Kho tại mục Địa điểm kho. Danh sách người có quyền xem chưa xác định [?].

Tham số lọc
Người dùng lọc dữ liệu dựa trên các trường của Địa điểm kho.

Nguồn dữ liệu và điều kiện chọn dòng
Báo cáo lấy dữ liệu từ các bản ghi Địa điểm kho.

Định dạng và khổ giấy
Báo cáo sử dụng định dạng nhãn (label). Khổ giấy sử dụng là mẫu nhãn sản phẩm.

In ấn và lưu trữ
Báo cáo in ra định dạng PDF. Hệ thống in nhiều bản ghi vào một tài liệu. Ngôn ngữ in chưa xác định [?]. Hệ thống không lưu bản in thành tệp đính kèm.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Contact Creation | có | - | - | - |
| Administrator | có | có | có | có |
| user | có | - | - | - |
| User | có | - | - | - |
| Administrator | có | - | - | - |
| User | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do mẫu dữ liệu có trường công ty và quy tắc lọc theo công ty áp dụng cho mọi người. Quyền truy cập được gộp từ các nhóm người dùng; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các nhóm người dùng khác nhau có quyền xem, tạo, chỉnh sửa hoặc xóa khác nhau trên mẫu dữ liệu. Một số nút như Quy tắc cất giữ bị ẩn dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền. Vai trò Quản trị viên mua hàng có quyền xem mẫu dữ liệu [?]. Vai trò Quản trị viên kho có quyền xem, tạo, chỉnh sửa và xóa mẫu dữ liệu. Vai trò Người dùng dự án có quyền xem mẫu dữ liệu.

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chứa | Danh sách dòng con của chứng từ | Địa điểm kho |
| Quy tắc lưu kho | Danh sách dòng con của chứng từ | Quy tắc lưu kho |
| Quant | Danh sách dòng con của chứng từ | Quant |
| Chế độ xem kho hàng | Danh sách dòng con của chứng từ | Kho hàng |
| Dòng dịch chuyển xuất hàng | Danh sách dòng con của chứng từ | Dịch chuyển sản phẩm (Dòng dịch chuyển tồn kho) |
| Dòng dịch chuyển nhập hàng | Danh sách dòng con của chứng từ | Dịch chuyển sản phẩm (Dòng dịch chuyển tồn kho) |
| Account Assets Conditions | Danh sách dòng con của chứng từ | Điều kiện tài sản tài khoản vị trí kho |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/kho_san_xuat/stock_location.md](../../_tech/kho_san_xuat/stock_location.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
