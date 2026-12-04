# Hồ sơ kỹ thuật: `asset.asset.report`

Mô tả: Assets Analysis  
Loại: model  
Thuộc tính: _description=Assets Analysis, _auto=False

## Số liệu

- Trường: 21 (Xboss 21, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 13, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_asset | Tùy chỉnh Xboss | define | report/account_asset_report.py:4 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | reports/account_asset_report.py:4 |
| xb_stock_asset_equipment | Tùy chỉnh Xboss | extend | reports/account_asset_report.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Year | `name` | Char | Tùy chỉnh Xboss | False | True | - | - | - | xb_account_asset:9 | - |
| - | `date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:10 | - |
| Depreciation Date | `depreciation_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:11 | - |
| Asset | `asset_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.asset.asset | xb_account_asset:12 | - |
| Asset category | `asset_category_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.asset.category | xb_account_asset:13 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner | xb_account_asset:14 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | - | - | `draft` = Draft; `open` = Running; `close` = Close; `stock_in` = Stock-In; `sold` = Sold; `disposed` = Disposed | xb_account_asset:15 | - |
| Amount of Depreciation Lines | `depreciation_value` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:18 | - |
| Amount of Installment Lines | `installment_value` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:19 | - |
| Posted | `move_check` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:20 | - |
| Installment Count | `installment_nbr` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:21 | - |
| Depreciation Count | `depreciation_nbr` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:22 | - |
| Gross Amount | `gross_value` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:23 | - |
| Posted Amount | `posted_value` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:24 | - |
| Unposted Amount | `unposted_value` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:25 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_account_asset:26 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:27 | - |
| Lot/Seria Number | `lot_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | stock.lot | xb_stock_asset:7 | - |
| Equipment | `equipment_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | maintenance.equipment | xb_stock_asset_equipment:7 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | xb_stock_asset_equipment:8 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.department | xb_stock_asset_equipment:9 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_from`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | report/account_asset_report.py:61 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | reports/account_asset_report.py:14 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_stock_asset_equipment | Tùy chỉnh Xboss | reports/account_asset_report.py:18 | Có | 0/2 | - | - | - | - | - | - |

### `_group_by`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | report/account_asset_report.py:72 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | reports/account_asset_report.py:19 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_stock_asset_equipment | Tùy chỉnh Xboss | reports/account_asset_report.py:23 | Có | 0/2 | - | - | - | - | - | - |

### `_select`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | report/account_asset_report.py:29 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | reports/account_asset_report.py:9 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_stock_asset_equipment | Tùy chỉnh Xboss | reports/account_asset_report.py:11 | Có | 0/2 | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | report/account_asset_report.py:80 | Không | - | - | - | 1 | - | - | gọi _from,_group_by,_select |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_asset_asset_report | Assets Analysis | graph,pivot | [('asset_category_id.type', '=', 'purchase')] | {'search_default_ftr_active': 1} | xb_account_asset |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_asset_asset_report | Assets | account.account_reports_management_menu | - | xb_account_asset |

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
| `account.group_account_user` | R--- | xb_account_asset |
| `group_asset_manager` | RWCD | xb_account_asset |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_account_asset.group_asset_manager` | Accounting Assets Management | account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_account_asset/report/account_asset_report.py:80 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:9 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:15 | Trường state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:18 | Trường depreciation_value không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:19 | Trường installment_value không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:20 | Trường move_check không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:21 | Trường installment_nbr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:22 | Trường depreciation_nbr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:24 | Trường posted_value không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/report/account_asset_report.py:27 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_asset/reports/account_asset_report.py:7 | Trường lot_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_asset_equipment/reports/account_asset_report.py:7 | Trường equipment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_asset_equipment/reports/account_asset_report.py:8 | Trường employee_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_asset_equipment/reports/account_asset_report.py:9 | Trường department_id không có trên view nào đã quét |
