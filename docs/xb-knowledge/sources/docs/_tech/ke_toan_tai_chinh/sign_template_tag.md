# Hồ sơ kỹ thuật: `sign.template.tag`

Mô tả: Sign Template Tag  
Loại: model  
Thuộc tính: _description=Sign Template Tag, _order=name

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sign | Tùy chỉnh Xboss | define | models/sign_template.py:338 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Tag Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_sign:347 | - |
| Color Index | `color` | Integer | Tùy chỉnh Xboss | - | - | _get_default_color | - | - | xb_sign:348 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `color` | field_default | _get_default_color | xb_sign |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `name_uniq` | unique (name) | Tag name already exists! | xb_sign/models/sign_template.py:338 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_default_color`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_template.py:344 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| sign_template_tag_action | Tags | - | - | - | xb_sign |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| xb_sign.sign_template_tag_menu | Tags | xb_sign.menu_sign_configuration | xb_sign.group_sign_manager | xb_sign |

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
| `group_sign_user` | R--- | xb_sign |
| `group_sign_manager` | RWCD | xb_sign |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_sign.group_sign_user` | User: Own Templates | base.group_user |
| `xb_sign.group_sign_manager` | Administrator | xb_sign.group_sign_user |
