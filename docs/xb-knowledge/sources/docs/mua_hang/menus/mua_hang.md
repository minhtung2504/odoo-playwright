# Menu: Mua hàng

Lĩnh vực: Mua hàng. Cập nhật: 2026-11-07.
Danh sách sinh từ khai báo menu của mã nguồn, nhãn tiếng Việt lấy từ bản dịch của từng chức năng. Mục nào chưa có bản dịch được ghi là tiếng Anh trong bảng.

## 1. Tổng quan
- Menu hiện: 13. Menu đang tắt (không hiện): 0.
- Menu không gắn nhóm quyền riêng: 8. Các menu này hiện theo quyền xem mục cha.
- Nhóm quyền được gắn trên menu: 4 nhóm.

## 2. Cây menu người dùng thấy

Bảng gom theo mục gốc. Đường dẫn bỏ mục gốc. Thứ tự là số thứ tự khai báo trong giao diện, (trống) nghĩa là dùng thứ tự mặc định.

### Mua hàng

| Đường dẫn | Tên trên giao diện | Mở | Nhóm quyền | Thứ tự |
|---|---|---|---|---|
| Control | Control (chưa có bản dịch) | - | không | 30 |
| Control → Hóa đơn đầu vào | Hóa đơn đầu vào | Hóa đơn đầu vào | Người dùng | 40 |
| Control → Vendor Bills | Vendor Bills (chưa có bản dịch) | Vendor Bills | không | 50 |
| Control → Đối soát hóa đơn đầu vào | Đối soát hóa đơn đầu vào | Đối soát hóa đơn đầu vào | Hiển thị đầy đủ tính năng kế toán | 45 |
| Cấu hình → Nhà sản xuất sản phẩm | Nhà sản xuất sản phẩm | - | Quản lý nhà sản xuất sản phẩm | 15 |
| Cấu hình → Nhà sản xuất sản phẩm → Manufacturer | Manufacturer (chưa có bản dịch) | Nhà sản xuất sản phẩm | Quản lý nhà sản xuất sản phẩm | 10 |
| Cấu hình → Notes | Notes (chưa có bản dịch) | - | không | 50 |
| Cấu hình → Notes → Templates Notes | Templates Notes (chưa có bản dịch) | Purchase Order Note Template | không | 20 |
| Cấu hình → Notes → Types Notes | Types Notes (chưa có bản dịch) | Purchase Order Note Type | không | 10 |
| Đơn hàng → Hợp đồng nhà thầu | Hợp đồng nhà thầu | Hợp đồng nhà thầu | không | - |

### Requisitions

| Đường dẫn | Tên trên giao diện | Mở | Nhóm quyền | Thứ tự |
|---|---|---|---|---|
| (gốc) | Requisitions (chưa có bản dịch) | - | base.group_user | - |
| Purchase Requisition | Purchase Requisition (chưa có bản dịch) | - | không | - |
| Purchase Requisition → Purchase Requisitions | Purchase Requisitions (chưa có bản dịch) | Purchase Requisitions | không | - |

## 3. Ai thấy menu nào

| Nhóm quyền | Số menu gắn nhóm |
|---|---|
| Quản lý nhà sản xuất sản phẩm | 2 |
| base.group_user | 1 |
| Người dùng | 1 |
| Hiển thị đầy đủ tính năng kế toán | 1 |

Menu không gắn nhóm riêng: 8. Các menu này hiện cho mọi người có quyền xem mục cha.

## 5. Nhãn chưa có bản dịch

Có 9 menu chưa có nhãn tiếng Việt trong bản dịch. Nhãn hiện là tiếng Anh, chờ BA chọn nhãn Việt.

| Đường dẫn | Nhãn hiện tại |
|---|---|
| Mua hàng → Control | Control |
| Mua hàng → Control → Vendor Bills | Vendor Bills |
| Mua hàng → Cấu hình → Nhà sản xuất sản phẩm → Manufacturer | Manufacturer |
| Mua hàng → Cấu hình → Notes | Notes |
| Mua hàng → Cấu hình → Notes → Templates Notes | Templates Notes |
| Mua hàng → Cấu hình → Notes → Types Notes | Types Notes |
| Requisitions | Requisitions |
| Requisitions → Purchase Requisition | Purchase Requisition |
| Requisitions → Purchase Requisition → Purchase Requisitions | Purchase Requisitions |

## Tham chiếu kỹ thuật
Mã menu là id khai báo trong mã nguồn, không kèm tên module. Tên module của từng mã nằm trong `_registry/provenance.json`.

| Mã menu | Tệp khai báo |
|---|---|
| `menu_purchase_control` | `views/menu_views.xml` |
| `menu_vendor_inbound_bill` | `views/vendor_inbound_bill_views.xml` |
| `menu_action_purchase_move_in_invoice_type` | `views/menu_views.xml` |
| `menu_einvoice_board_purchase` | `views/vendor_inbound_bill_views.xml` |
| `manufacturer_product_main_menu` | `views/product_manufacturer_views.xml` |
| `manufacturer_product_menu` | `views/product_manufacturer_views.xml` |
| `purchase_order_note` | `views/menus.xml` |
| `purchase_order_note_template` | `views/menus.xml` |
| `purchase_order_note_type` | `views/menus.xml` |
| `menu_sub_contract` | `views/sub_contract_view.xml` |
| `menu_purchase_requisition` | `views/purchase_requisition_view.xml` |
| `menu_item_purchase_requisition` | `views/purchase_requisition_view.xml` |
| `menu_action_purchase_requisition` | `views/purchase_requisition_view.xml` |
