# Hồ sơ kỹ thuật: `asset.dispose.wizard`

Mô tả: Asset Dispose Wizard  
Loại: transient  
Thuộc tính: _description=Asset Dispose Wizard

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_asset | Tùy chỉnh Xboss | define | wizard/asset_dispose_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Asset | `asset_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | account.asset.asset | xb_account_asset:9 | - |
| Disposed Date | `disposed_date` | Date | Tùy chỉnh Xboss | True | - | fields.Date.today | - | - | xb_account_asset:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `disposed_date` | field_default | fields.Date.today | xb_account_asset |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Dispose | `action_dispose` | object | - | - | - | xb_account_asset |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_dispose`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_dispose_wizard.py:17 | Không | - | - | - | - | - | You may only dispose one asset at a time; The disposed date cannot be set before the first accounting date! | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_asset_dispose | Asset Dispose | tree,form | - | - | xb_account_asset |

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
