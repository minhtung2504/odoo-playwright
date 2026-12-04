# Menu: Bán hàng

Lĩnh vực: Bán hàng. Cập nhật: 2026-11-07.
Danh sách sinh từ khai báo menu của mã nguồn, nhãn tiếng Việt lấy từ bản dịch của từng chức năng. Mục nào chưa có bản dịch được ghi là tiếng Anh trong bảng.

## 1. Tổng quan
- Menu hiện: 5. Menu đang tắt (không hiện): 0.
- Menu không gắn nhóm quyền riêng: 2. Các menu này hiện theo quyền xem mục cha.
- Nhóm quyền được gắn trên menu: 2 nhóm.

## 2. Cây menu người dùng thấy

Bảng gom theo mục gốc. Đường dẫn bỏ mục gốc. Thứ tự là số thứ tự khai báo trong giao diện, (trống) nghĩa là dùng thứ tự mặc định.

### Bán hàng

| Đường dẫn | Tên trên giao diện | Mở | Nhóm quyền | Thứ tự |
|---|---|---|---|---|
| Báo cáo → Tổng hợp | Tổng hợp | Phân tích bán | không | 1 |
| Đơn hàng → Blanket Order Lines | Blanket Order Lines (chưa có bản dịch) | Blanket Order Lines | Người dùng: Chỉ tài liệu của chính mình | 21 |
| Đơn hàng → Blanket Orders | Blanket Orders (chưa có bản dịch) | Blanket Orders | Quản trị viên | 20 |
| Đơn hàng → Customer Contracts | Customer Contracts (chưa có bản dịch) | Customer Contracts | Người dùng: Chỉ tài liệu của chính mình | 20 |

### CRM

| Đường dẫn | Tên trên giao diện | Mở | Nhóm quyền | Thứ tự |
|---|---|---|---|---|
| Báo cáo → Phân tích chuyển đổi | Phân tích chuyển đổi | Phân tích chuyển đôỉ tiềm năng | không | 30 |

## 3. Ai thấy menu nào

| Nhóm quyền | Số menu gắn nhóm |
|---|---|
| Người dùng: Chỉ tài liệu của chính mình | 2 |
| Quản trị viên | 1 |

Menu không gắn nhóm riêng: 2. Các menu này hiện cho mọi người có quyền xem mục cha.

## 5. Nhãn chưa có bản dịch

Có 3 menu chưa có nhãn tiếng Việt trong bản dịch. Nhãn hiện là tiếng Anh, chờ BA chọn nhãn Việt.

| Đường dẫn | Nhãn hiện tại |
|---|---|
| Bán hàng → Đơn hàng → Blanket Order Lines | Blanket Order Lines |
| Bán hàng → Đơn hàng → Blanket Orders | Blanket Orders |
| Bán hàng → Đơn hàng → Customer Contracts | Customer Contracts |

## Tham chiếu kỹ thuật
Mã menu là id khai báo trong mã nguồn, không kèm tên module. Tên module của từng mã nằm trong `_registry/provenance.json`.

| Mã menu | Tệp khai báo |
|---|---|
| `menu_report_dashboard` | `report/sale_report_views.xml` |
| `menu_sale_blanket_order_line` | `views/sale_blanket_order_line_views.xml` |
| `menu_blanket_order_config` | `views/sale_blanket_order_views.xml` |
| `menu_customer_contract` | `views/customer_contract_view.xml` |
| `crm_menu_conversion_analysis` | `views/crm_menu_views.xml` |
