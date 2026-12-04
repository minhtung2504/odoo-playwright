# Hồ sơ kỹ thuật: `asset.stock.in.wizard`

Mô tả: Asset Stock In  
Loại: transient  
Thuộc tính: _description=Asset Stock In

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_stock_asset | Tùy chỉnh Xboss | define | wizard/asset_stock_in_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Asset | `asset_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | account.asset.asset | xb_stock_asset:9 | - |
| Date of Transfer | `date` | Datetime | Tùy chỉnh Xboss | True | - | fields.Datetime.now | - | - | xb_stock_asset:10 | - |
| Stock-in Location | `location_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | stock.location | xb_stock_asset:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `asset_id` | default_get | - | xb_stock_asset |
| `date` | field_default | fields.Datetime.now | xb_stock_asset |
| `location_id` | default_get | - | xb_stock_asset |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Stock-in | `create_asset_stock_in` | object | - | - | - | xb_stock_asset |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create_asset_stock_in`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | wizard/asset_stock_in_wizard.py:27 | Không | - | - | - | - | 1 | Emptying the Lot/Serial Number is not allowed when transfering!; The Date of Transfer cannot be set before purchase date/stock input date! | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | wizard/asset_stock_in_wizard.py:16 | Có | 2/5 | asset_id, location_id | - | - | - | You may only stock-in one asset at a time. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| asset_stock_in_action | Asset Stock-in | tree,form | - | - | xb_stock_asset |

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
| `xb_account_asset.group_asset_manager` | RWCD | xb_stock_asset |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_account_asset.group_asset_manager` | Accounting Assets Management | account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_stock_asset/wizard/asset_stock_in_wizard.py:27 create_asset_stock_in | Chạy quyền hệ thống (1 chỗ) |
