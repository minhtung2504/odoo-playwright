# Hồ sơ kỹ thuật: `asset.revaluation.wizard`

Mô tả: Revaluation Wizard of Asset  
Loại: transient  
Thuộc tính: _description=Revaluation Wizard of Asset

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_asset | Tùy chỉnh Xboss | define | wizard/asset_revaluation.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reason | `name` | Text | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_asset:10 | - |
| Date of Revaluation | `revaluation_date` | Date | Tùy chỉnh Xboss | True | - | lambda self: fields.Date.context_today(self) | - | - | xb_account_asset:11 | - |
| Method | `method` | Selection | Tùy chỉnh Xboss | True | - | decrease | - | `decrease` = Decrease; `increase` = Increase | xb_account_asset:12 | - |
| Value | `value` | Float | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_asset:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `method` | field_default | decrease | xb_account_asset |
| `revaluation_date` | field_default | lambda self: fields.Date.context_today(self) | xb_account_asset |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Revaluation | `button_revaluation` | object | - | - | - | xb_account_asset |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `button_revaluation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | wizard/asset_revaluation.py:15 | Không | - | - | tạo ? | - | - | Revaluation Value must be greater than 0.; Date of Revaluation must be greater than Date or First Accounting Date of Asset.; Revaluation Value must be lesser than Residual Value of Asset. | mở ir.actions.act_window_close |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_asset_revaluation | Revaluation Asset | tree,form | - | - | xb_account_asset |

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
