# Hồ sơ kỹ thuật: `sign.item.type`

Mô tả: Signature Item Type  
Loại: model  
Thuộc tính: _description=Signature Item Type

## Số liệu

- Trường: 7 (Xboss 7, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sign | Tùy chỉnh Xboss | define | models/sign_template.py:402 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Field Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_sign:406 | - |
| Type | `item_type` | Selection | Tùy chỉnh Xboss | True | - | text | - | `signature` = Signature; `initial` = Initial; `text` = Text; `textarea` = Multiline Text; `checkbox` = Checkbox; `selection` = Selection | xb_sign:407 | - |
| - | `tip` | Char | Tùy chỉnh Xboss | True | - | fill in | - | - | xb_sign:416 | - |
| - | `placeholder` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:417 | - |
| Default Width | `default_width` | Float | Tùy chỉnh Xboss | True | - | 0.15 | - | - | xb_sign:419 | - |
| Default Height | `default_height` | Float | Tùy chỉnh Xboss | True | - | 0.015 | - | - | xb_sign:420 | - |
| Auto-fill Partner Field | `auto_field` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:421 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `default_height` | field_default | 0.015 | xb_sign |
| `default_width` | field_default | 0.15 | xb_sign |
| `item_type` | field_default | text | xb_sign |
| `tip` | field_default | fill in | xb_sign |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_auto_field_exists` | auto_field | Malformed expression: %(exp)s | xb_sign/models/sign_template.py:425 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_auto_field_exists`
Decorator: `api.constrains('auto_field')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:425 | Không | - | - | - | - | - | Malformed expression: %(exp)s | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| sign_item_type_action | Signature Item Type | tree,form | - | - | xb_sign |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| xb_sign.sign_item_type_menu | Field Types | xb_sign.menu_sign_configuration | base.group_no_one | xb_sign |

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
| `group_sign_user` | RWCD | xb_sign |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_sign.group_sign_user` | User: Own Templates | base.group_user |
