# Hồ sơ kỹ thuật: `partner.field.required`

Mô tả: Partner Field Required  
Loại: model  
Thuộc tính: _description=Partner Field Required, _order=sequence,id desc, _rec_name=name

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_partner_type | Tùy chỉnh Xboss | define | models/partner_field_required.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_partner_type:11 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_partner_type:12 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_partner_type:13 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_partner_type:14 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `address` = Address; `other` = Other | xb_partner_type:15 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_partner_type |
| `sequence` | field_default | 10 | xb_partner_type |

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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_partner_type |
| `base.group_system` | RWCD | xb_partner_type |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_partner_type/models/partner_field_required.py:11 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_type/models/partner_field_required.py:12 | Trường code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_type/models/partner_field_required.py:13 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_type/models/partner_field_required.py:14 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_type/models/partner_field_required.py:15 | Trường type không có trên view nào đã quét |
