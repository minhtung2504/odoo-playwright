# Hồ sơ kỹ thuật: `asset.fill.missing.values.wizard`

Mô tả: Fill missing values to Asset  
Loại: transient  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Fill missing values to Asset

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_asset | Tùy chỉnh Xboss | define | wizard/asset_fill_missing_values_wizard.py:5 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | wizard/asset_fill_missing_values_wizard.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| First Accounting Date | `first_accounting_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_asset:10 | - |
| Lot/Seria Number | `production_lot_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.lot | xb_stock_asset:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `analytic_distribution` | default_get | - | xb_account_asset |
| `first_accounting_date` | default_get | - | xb_account_asset |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Fill | `action_fill_missing_values` | object | - | - | - | xb_account_asset |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_account_asset_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_fill_missing_values_wizard.py:28 | Không | - | analytic_distribution, first_accounting_date | - | - | 1 | - | - |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | wizard/asset_fill_missing_values_wizard.py:9 | Có | 1/2 | production_lot_id | - | - | - | - | - |

### `_update_account_asset_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_fill_missing_values_wizard.py:41 | Không | - | - | - | - | 1 | - | gọi _prepare_account_asset_vals |

### `action_fill_missing_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_fill_missing_values_wizard.py:49 | Không | - | - | - | - | - | You may only fill missing values to one asset at a time!; You may only fill missing values to one asset that in draft / open state! | gọi _update_account_asset_vals |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_fill_missing_values_wizard.py:16 | Có | 0/6 | analytic_distribution, first_accounting_date | - | - | 1 | No asset found! | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| fill_missing_values_to_asset_wizard_action | Fill missing values to Asset | form | - | - | xb_account_asset |

## Menu

không có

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
| `group_asset_manager` | RWCD | xb_account_asset |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_account_asset.group_asset_manager` | Accounting Assets Management | account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_account_asset/wizard/asset_fill_missing_values_wizard.py:16 default_get | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/wizard/asset_fill_missing_values_wizard.py:28 _prepare_account_asset_vals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/wizard/asset_fill_missing_values_wizard.py:41 _update_account_asset_vals | Chạy quyền hệ thống (1 chỗ) |
