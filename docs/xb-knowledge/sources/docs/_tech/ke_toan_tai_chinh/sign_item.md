# Hồ sơ kỹ thuật: `sign.item`

Mô tả: Fields to be sign on Document  
Loại: model  
Thuộc tính: _description=Fields to be sign on Document, _order=page asc, posY asc, posX asc, _rec_name=template_id

## Số liệu

- Trường: 13 (Xboss 13, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sign | Tùy chỉnh Xboss | define | models/sign_template.py:376 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Document Template | `template_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sign.template | xb_sign:382 | - |
| Type | `type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sign.item.type | xb_sign:384 | - |
| - | `required` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_sign:386 | - |
| Responsible | `responsible_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sign.item.role | xb_sign:387 | - |
| Selection options | `option_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | sign.item.option | xb_sign:389 | - |
| Field Name | `name` | Char | Tùy chỉnh Xboss | - | - | lambda self: self.type_id.placeholder | - | - | xb_sign:391 | - |
| Document Page | `page` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_sign:392 | - |
| Position X | `posX` | Float | Tùy chỉnh Xboss | True | - | - | - | - | xb_sign:393 | - |
| Position Y | `posY` | Float | Tùy chỉnh Xboss | True | - | - | - | - | xb_sign:394 | - |
| - | `width` | Float | Tùy chỉnh Xboss | True | - | - | - | - | xb_sign:395 | - |
| - | `height` | Float | Tùy chỉnh Xboss | True | - | - | - | - | xb_sign:396 | - |
| - | `alignment` | Char | Tùy chỉnh Xboss | True | - | center | - | - | xb_sign:397 | - |
| - | `transaction_id` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:399 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `alignment` | field_default | center | xb_sign |
| `name` | field_default | lambda self: self.type_id.placeholder | xb_sign |
| `page` | field_default | 1 | xb_sign |
| `required` | field_default | True | xb_sign |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

không có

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ir_rule_sign_item_group_sign_manager | sign.item: group_sign_manager: Create and manage template items | [('template_id.has_sign_requests', '=', False)] | ['xb_sign.group_sign_manager'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_sign |
| ir_rule_sign_item_group_sign_manager_readonly | sign.item: group_sign_manager: Readonly access to template items | [(1, '=', 1)] | ['xb_sign.group_sign_manager'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_sign |
| ir_rule_sign_item_group_sign_user_readonly | sign.item: group_sign_user: Read template items | ['\|', ('template_id.authorized_ids', 'in', user.id), '\|', ('template_id.group_ids', 'in', user.groups_id.ids), ('template_id.user_id', '=', user.id)] | ['xb_sign.group_sign_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_sign |
| ir_rule_sign_item_group_sign_user_edit | sign.item: group_sign_user: Create and manage template items | ['&', ('template_id.has_sign_requests', '=', False), '\|', ('template_id.authorized_ids', 'in', user.id), '\|', ('template_id.group_ids', 'in', user.groups_id.ids), ('template_id.user_id', '=', user.i | ['xb_sign.group_sign_user'] | {'read': 'False', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_sign |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_sign_user` | RWCD | xb_sign |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_sign.group_sign_user` | User: Own Templates | base.group_user |
| `xb_sign.group_sign_manager` | Administrator | xb_sign.group_sign_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_sign/models/sign_template.py:382 | Trường template_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_template.py:389 | Trường option_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_template.py:391 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_template.py:397 | Trường alignment không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_template.py:399 | Trường transaction_id không có trên view nào đã quét |
