# Hồ sơ kỹ thuật: `wizard.l10n_vn.stock_inout`

Mô tả: Vietnam C200 Stock In/Out Report Wizard  
Loại: transient  
Kế thừa: `wizard.stock.report.common`  
Thuộc tính: _description=Vietnam C200 Stock In/Out Report Wizard

## Số liệu

- Trường: 1 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 1; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | define | wizard/l10n_vn_stock_inout.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Type | `type` | Selection | Tùy chỉnh Xboss | True | - | in | - | `in` = In; `out` = Out | l10n_vn_xb_stock_reports:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `type` | field_default | in | l10n_vn_xb_stock_reports |
| `type` | action_context | 'in' | l10n_vn_xb_stock_reports action_wizard_stock_in |
| `type` | action_context | 'out' | l10n_vn_xb_stock_reports action_wizard_stock_out |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_stock_reports | Tùy chỉnh Xboss | wizard/l10n_vn_stock_inout.py:14 | Không | - | - | - | - | - | - | ref l10n_vn_xb_stock_reports.act_report_stock_inout |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_wizard_stock_in | STOCK-IN REPORT | form | - | {'default_type': 'in'} | l10n_vn_xb_stock_reports |
| action_wizard_stock_out | STOCK-OUT REPORT | form | - | {'default_type': 'out'} | l10n_vn_xb_stock_reports |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_wizard_stock_in_account | Stock-In Report | xb_menu_stock_report | account.group_account_user | l10n_vn_xb_stock_reports |
| menu_wizard_stock_out_account | Stock-Out Report | xb_menu_stock_report | account.group_account_user | l10n_vn_xb_stock_reports |
| menu_wizard_stock_in | Stock-In Report | menu_l10n_vn_stock_legal_reports | stock.group_stock_manager | l10n_vn_xb_stock_reports |
| menu_wizard_stock_out | Stock-Out Report | menu_l10n_vn_stock_legal_reports | stock.group_stock_manager | l10n_vn_xb_stock_reports |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| act_report_stock_inout | Stock In/Out | qweb-pdf | l10n_vn_xb_stock_reports.report_stockinout | xb_wh_vn_report_paperformat_euro_landscape | l10n_vn_xb_stock_reports |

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
| env_ref | Trung bình | l10n_vn_xb_stock_reports/wizard/l10n_vn_stock_inout.py:14 _print_report | Tham chiếu cứng: l10n_vn_xb_stock_reports.act_report_stock_inout |
