# Menu: Tồn kho và sản xuất

Lĩnh vực: Kho – Sản xuất. Cập nhật: 2026-11-07.
Danh sách sinh từ khai báo menu của mã nguồn, nhãn tiếng Việt lấy từ bản dịch của từng chức năng. Mục nào chưa có bản dịch được ghi là tiếng Anh trong bảng.

## 1. Tổng quan
- Menu hiện: 11. Menu đang tắt (không hiện): 0.
- Menu không gắn nhóm quyền riêng: 3. Các menu này hiện theo quyền xem mục cha.
- Nhóm quyền được gắn trên menu: 3 nhóm.

## 2. Cây menu người dùng thấy

Bảng gom theo mục gốc. Đường dẫn bỏ mục gốc. Thứ tự là số thứ tự khai báo trong giao diện, (trống) nghĩa là dùng thứ tự mặc định.

### Tồn kho

| Đường dẫn | Tên trên giao diện | Mở | Nhóm quyền | Thứ tự |
|---|---|---|---|---|
| Báo cáo luật định Việt Nam | Báo cáo luật định Việt Nam | - | Quản trị viên | 99 |
| Báo cáo luật định Việt Nam → Bảng kê Xuất-Nhập-Tồn (S11-DN) | Bảng kê Xuất-Nhập-Tồn (S11-DN) | BẢNG KÊ NHẬP - XUẤT - TỒN HÀNG HÓA | Quản trị viên | 2 |
| Báo cáo luật định Việt Nam → Bảng kê nhập kho hàng hóa | Bảng kê nhập kho hàng hóa | BẢNG KÊ NHẬP KHO HÀNG HÓA | Quản trị viên | 3 |
| Báo cáo luật định Việt Nam → Bảng kê xuất kho hàng hóa | Bảng kê xuất kho hàng hóa | BẢNG KÊ XUẤT KHO HÀNG HÓA | Quản trị viên | 4 |
| Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN) | Sổ chi tiết vật liệu, dụng cụ (S10-DN) | SỔ CHI TIẾT VẬT LIỆU, DỤNG CỤ (S10-DN) | Quản trị viên | 1 |
| Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN) | Thẻ Kho (S12-DN) | THẺ KHO (S12-DN) | Quản trị viên | 5 |
| Báo cáo → Báo cáo Tuổi tồn kho | Báo cáo Tuổi tồn kho | Báo cáo Tuổi tồn kho | không | - |
| Báo cáo → Phân tích kho | Phân tích kho | Phân tích kho | không | 1 |
| Hoạt động → Import Opening Stock | Import Opening Stock (chưa có bản dịch) | Import Opening Stock | không | 900 |
| Hoạt động → Lệnh chuyển hàng → Dịch chuyển tài sản | Dịch chuyển tài sản | Dịch chuyển tài sản | Quản lý nhiều vị trí tồn kho | 23 |
| Sản phẩm → Lý do trả hàng | Lý do trả hàng | Lý do trả hàng | Quản lý lý do trả lại | 99 |

## 3. Ai thấy menu nào

| Nhóm quyền | Số menu gắn nhóm |
|---|---|
| Quản trị viên | 6 |
| Quản lý nhiều vị trí tồn kho | 1 |
| Quản lý lý do trả lại | 1 |

Menu không gắn nhóm riêng: 3. Các menu này hiện cho mọi người có quyền xem mục cha.

## 5. Nhãn chưa có bản dịch

Có 1 menu chưa có nhãn tiếng Việt trong bản dịch. Nhãn hiện là tiếng Anh, chờ BA chọn nhãn Việt.

| Đường dẫn | Nhãn hiện tại |
|---|---|
| Tồn kho → Hoạt động → Import Opening Stock | Import Opening Stock |

## Tham chiếu kỹ thuật
Mã menu là id khai báo trong mã nguồn, không kèm tên module. Tên module của từng mã nằm trong `_registry/provenance.json`.

| Mã menu | Tệp khai báo |
|---|---|
| `menu_l10n_vn_stock_legal_reports` | `views/stock_view.xml` |
| `menu_wizard_c200_s11dn` | `wizard/l10n_vn_c200_s11dn_views.xml` |
| `menu_wizard_stock_in` | `wizard/l10n_vn_stock_inout_views.xml` |
| `menu_wizard_stock_out` | `wizard/l10n_vn_stock_inout_views.xml` |
| `menu_wizard_c200_s10dn` | `wizard/l10n_vn_c200_s10dn_views.xml` |
| `menu_wizard_c200_s12dn` | `wizard/l10n_vn_c200_s12dn_views.xml` |
| `menu_action_stock_age_report` | `views/menu_action.xml` |
| `stock_report_menu` | `report/stock_report_views.xml` |
| `menu_stock_import_opening` | `wizard/stock_import_opening_quantity_wizard_views.xml` |
| `asset_allocation_picking` | `views/stock_picking_views.xml` |
| `menu_product_return_reason` | `views/menu.xml` |
