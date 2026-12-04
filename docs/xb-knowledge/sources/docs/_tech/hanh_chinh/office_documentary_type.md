# Hồ sơ kỹ thuật: `office.documentary.type`

Mô tả: Office Document Type  
Loại: model  
Thuộc tính: _description=Office Document Type, _check_company_auto=True

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_office | Tùy chỉnh Xboss | define | models/office_documentary_type.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_office:13 | - |
| - | `sequence_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.sequence | xb_office:14 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_office:15 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_office |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| office_documentary_type_action | Documentary type | list | - | - | xb_office |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| office_documentary_type_config_menu | - | xb_document_base.document_master_data_menu_root | xb_document_base.document_group_user | xb_office |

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
| `xb_document_base.document_group_user` | R--- | xb_office |
| `xb_document_base.document_group_manager` | RWCD | xb_office |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_document_base.document_group_user` | Officer | base.group_user |
| `xb_document_base.document_group_manager` | Administrator | document_group_user |
