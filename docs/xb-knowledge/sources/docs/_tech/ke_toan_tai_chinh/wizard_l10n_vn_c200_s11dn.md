# Hồ sơ kỹ thuật: `wizard.l10n_vn.c200_s11dn`

Mô tả: Vietnam C200 S11-DN Report Wizard  
Loại: transient  
Kế thừa: `wizard.stock.report.common`  
Thuộc tính: _description=Vietnam C200 S11-DN Report Wizard

## Số liệu

- Trường: 1 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 15 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | define | wizard/l10n_vn_c200_s11dn.py:12 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Product Category | `product_categ_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.category | l10n_vn_xb_stock_reports:17 | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_warehouse_id` | warehouse_id, location_id, date_from, date_to, product_categ_id | - | l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s11dn.py:27 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Export XLSX | `action_export_xlsx_report` | object | - | - | - | l10n_vn_xb_stock_reports |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_define_format`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:112 | Không | - | - | - | - | - | - | - |

### `_onchange_warehouse_id`
Decorator: `api.onchange('warehouse_id', 'location_id', 'date_from', 'date_to', 'product_categ_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:27 | Có | 0/1 | - | - | - | - | - | - |

### `_prepare_print_report_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:35 | Có | 0/2 | - | - | - | - | - | - |

### `_print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:31 | Không | - | - | - | - | - | - | ref l10n_vn_xb_stock_reports.act_report_c200_s11dn |

### `_render_footer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:332 | Không | - | - | - | - | - | - | - |

### `_render_header`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:214 | Không | - | logo | - | - | - | - | gọi get_report_datetime |

### `_render_table_header`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:375 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:476 | Không | - | - | - | - | - | - | gọi _render_footer,_render_header,_render_table_header |

### `action_export_xlsx_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:40 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `create_xlsx_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:69 | Không | - | - | - | - | - | - | gọi generate_xlsx_report,get_workbook_options,prepare_xlsx_data |

### `generate_xlsx_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:103 | Không | - | - | - | - | - | - | gọi _define_format,_render_xlsx_report |

### `get_report_datetime`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:58 | Không | - | - | - | - | - | - | - |

### `get_report_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:46 | Không | - | - | - | - | - | - | - |

### `get_workbook_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:109 | Không | - | - | - | - | - | - | - |

### `prepare_xlsx_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_c200_s11dn.py:80 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_wizard_c200_s11dn | GENERAL INVENTORY JOURNAL | form | - | - | l10n_vn_xb_stock_reports |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_wizard_c200_s11dn_account | General Inventory Journal (S11-DN) | xb_menu_stock_report | account.group_account_user | l10n_vn_xb_stock_reports |
| menu_wizard_c200_s11dn | General Inventory Journal (S11-DN) | menu_l10n_vn_stock_legal_reports | stock.group_stock_manager | l10n_vn_xb_stock_reports |

## Báo cáo in

không có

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
| env_ref | Trung bình | l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s11dn.py:31 _print_report | Tham chiếu cứng: l10n_vn_xb_stock_reports.act_report_c200_s11dn |
