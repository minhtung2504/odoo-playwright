# Hồ sơ kỹ thuật: `custom.sign.rule`

Mô tả: Custom Sign Rule  
Loại: model  
Thuộc tính: _description=Custom Sign Rule

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sign_rule | Tùy chỉnh Xboss | define | models/custom_sign_rule.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign_rule:7 | - |
| Usage | `usage` | Selection | Tùy chỉnh Xboss | - | - | - | - | `contract` = Contract | xb_sign_rule:8 | - |
| Source Template | `source_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sign.template | xb_sign_rule:9 | - |
| Depends On Template | `target_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sign.template | xb_sign_rule:10 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| custom_sign_rule_action | Custom Sign Rule | tree,form | - | - | xb_sign_rule |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| xb_sign_rule.custom_sign_rule | Sign Rule | xb_sign.menu_sign_configuration | xb_sign.manage_template_access | xb_sign_rule |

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
| `xb_sign.manage_template_access` | RWCD | xb_sign_rule |
| `xb_sign.group_sign_user` | R--- | xb_sign_rule |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_sign.manage_template_access` | Manage template access | - |
| `xb_sign.group_sign_user` | User: Own Templates | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_sign_rule/models/custom_sign_rule.py:8 | Trường usage không có trên view nào đã quét |
