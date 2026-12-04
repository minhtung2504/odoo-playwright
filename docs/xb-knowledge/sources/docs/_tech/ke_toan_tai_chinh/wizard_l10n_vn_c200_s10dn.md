# Hồ sơ kỹ thuật: `wizard.l10n_vn.c200_s10dn`

Mô tả: Vietnam C200 S10-DN Report Wizard  
Loại: transient  
Kế thừa: `wizard.stock.report.common`  
Thuộc tính: _description=Vietnam C200 S10-DN Report Wizard

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 2; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | define | wizard/l10n_vn_c200_s10dn.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | product.product | l10n_vn_xb_stock_reports:9 | - |
| Product Description | `description` | Text | Tùy chỉnh Xboss | - | True | - | related `product_id.description_picking` | - | l10n_vn_xb_stock_reports:10 | - |
| - | `uom_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `product_id.uom_id` | uom.uom | l10n_vn_xb_stock_reports:11 | - |
| Report Template | `report_template` | Selection | Tùy chỉnh Xboss | True | - | c99 | - | `c200` = Circular 200; `c99` = Circular 99 | l10n_vn_xb_stock_reports:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `description` | related | product_id.description_picking | - |
| `report_template` | field_default | c99 | l10n_vn_xb_stock_reports |
| `uom_id` | related | product_id.uom_id | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s10dn.py:17 | Không | - | - | - | - | - | - | ref 'l10n_vn_xb_stock_reports.%s' % report_xmlid |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_wizard_c200_s10dn | PRODUCT JOURNAL (S10-DN) | form | - | - | l10n_vn_xb_stock_reports |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_wizard_c200_s10dn_account | Product Journal (S10-DN) | xb_menu_stock_report | account.group_account_user | l10n_vn_xb_stock_reports |
| menu_wizard_c200_s10dn | Product Journal (S10-DN) | menu_l10n_vn_stock_legal_reports | stock.group_stock_manager | l10n_vn_xb_stock_reports |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| act_report_c200_s10dn | Product Journal (S10-DN) | qweb-pdf | l10n_vn_xb_stock_reports.report_c200_s10dn | xb_wh_vn_report_paperformat_euro_landscape | l10n_vn_xb_stock_reports |
| act_report_c99_s10dn | Product Journal (S10-DN) - Circular 99 | qweb-pdf | l10n_vn_xb_stock_reports.report_c99_s10dn | paperformat_c99_s10dn | l10n_vn_xb_stock_reports |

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
| env_ref | Trung bình | l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn.py:17 _print_report | Tham chiếu cứng: 'l10n_vn_xb_stock_reports.%s' % report_xmlid |
