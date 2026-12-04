# Hồ sơ kỹ thuật: `asset.modify`

Mô tả: Modify Asset  
Loại: transient  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Modify Asset

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_asset | Tùy chỉnh Xboss | define | wizard/asset_modify.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reason | `name` | Text | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_asset:10 | - |
| Number of Depreciations | `method_number` | Integer | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_asset:11 | - |
| Period Length | `method_period` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_asset:12 | - |
| Ending date | `method_end` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_asset:13 | - |
| Asset Method Time | `asset_method_time` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_asset_method_time` | - | xb_account_asset:14 | - |
| Option | `option` | Selection | Tùy chỉnh Xboss | True | - | change_duration | - | `change_duration` = Change Duration; `change_analytic` = Change Analytic Distribution | xb_account_asset:15 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `analytic_distribution` | default_get | - | xb_account_asset |
| `asset_method_time` | default_get | - | xb_account_asset |
| `asset_method_time` | compute | - | xb_account_asset |
| `method_end` | default_get | - | xb_account_asset |
| `method_number` | default_get | - | xb_account_asset |
| `method_period` | default_get | - | xb_account_asset |
| `name` | default_get | - | xb_account_asset |
| `option` | field_default | change_duration | xb_account_asset |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `asset_method_time` | `_compute_asset_method_time` | Không | - | xb_account_asset/wizard/asset_modify.py:20 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Modify | `modify` | object | - | - | - | xb_account_asset |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_asset_method_time`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_modify.py:20 | Không | - | asset_method_time | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_modify.py:30 | Có | 0/8 | analytic_distribution, asset_method_time, method_end, method_number, method_period, name | - | - | - | - | - |

### `modify`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_modify.py:48 | Không | - | analytic_distribution | - | - | - | Adjusted number of depreciation cant be smaller than number of depreciation linked to journal entry | message_post; mở ir.actions.act_window_close |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_asset_modify | Modify Asset | tree,form | - | - | xb_account_asset |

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
