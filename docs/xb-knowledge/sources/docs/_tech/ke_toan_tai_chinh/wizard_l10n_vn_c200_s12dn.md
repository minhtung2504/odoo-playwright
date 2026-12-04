# Hồ sơ kỹ thuật: `wizard.l10n_vn.c200_s12dn`

Mô tả: Vietnam C200 S12-DN Report Wizard  
Loại: transient  
Kế thừa: `wizard.stock.report.common`  
Thuộc tính: _description=Vietnam C200 S12-DN Report Wizard

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 1; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | define | wizard/l10n_vn_c200_s12dn.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | product.product | l10n_vn_xb_stock_reports:9 | - |
| Product Description | `description` | Text | Tùy chỉnh Xboss | - | True | - | related `product_id.description_picking` | - | l10n_vn_xb_stock_reports:10 | - |
| - | `uom_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `product_id.uom_id` | uom.uom | l10n_vn_xb_stock_reports:11 | - |
| Internal Reference | `default_code` | Char | Tùy chỉnh Xboss | - | True | - | related `product_id.default_code` | - | l10n_vn_xb_stock_reports:12 | - |
| Opening Date | `opening_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_opening_date` | - | l10n_vn_xb_stock_reports:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `default_code` | related | product_id.default_code | - |
| `description` | related | product_id.description_picking | - |
| `opening_date` | compute | ['product_id', 'location_id'] | l10n_vn_xb_stock_reports |
| `uom_id` | related | product_id.uom_id | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `opening_date` | `_compute_opening_date` | Không | product_id, location_id | l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py:16 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_opening_date`
Decorator: `api.depends('product_id', 'location_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s12dn.py:16 | Không | - | opening_date | - | - | - | - | - |

### `_print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s12dn.py:25 | Không | - | - | - | - | - | - | ref l10n_vn_xb_stock_reports.act_report_c200_s12dn |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_wizard_c200_s12dn | STOCK CARD (S12-DN) | form | - | - | l10n_vn_xb_stock_reports |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_wizard_c200_s12dn_account | Stock Card (S12-DN) | xb_menu_stock_report | account.group_account_user | l10n_vn_xb_stock_reports |
| menu_wizard_c200_s12dn | Stock Card (S12-DN) | menu_l10n_vn_stock_legal_reports | stock.group_stock_manager | l10n_vn_xb_stock_reports |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| act_report_c200_s12dn | Stock Card | qweb-pdf | l10n_vn_xb_stock_reports.report_c200_s12dn | xb_wh_vn_report_s12dn_thekho_portrait | l10n_vn_xb_stock_reports |

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `stock.group_stock_manager` | RWC- | l10n_vn_xb_stock_reports |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `stock.group_stock_manager` | Administrator | group_stock_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py:25 _print_report | Tham chiếu cứng: l10n_vn_xb_stock_reports.act_report_c200_s12dn |
| field_not_on_view | Thấp | l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py:10 | Trường description không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py:11 | Trường uom_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py:12 | Trường default_code không có trên view nào đã quét |
