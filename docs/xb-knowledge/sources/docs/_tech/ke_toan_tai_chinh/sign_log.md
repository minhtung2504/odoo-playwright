# Hồ sơ kỹ thuật: `sign.log`

Mô tả: Sign requests access history  
Loại: model  
Thuộc tính: _order=log_date, id, _description=Sign requests access history

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 8 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 2
- Phát hiện: {'Cao': 1, 'Trung bình': 1, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sign | Tùy chỉnh Xboss | define | models/sign_log.py:16 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `log_date` | Datetime | Tùy chỉnh Xboss | True | - | fields.Datetime.now | - | - | xb_sign:22 | - |
| - | `sign_request_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sign.request | xb_sign:23 | - |
| - | `sign_request_item_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sign.request.item | xb_sign:24 | - |
| - | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_sign:26 | - |
| - | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_sign:27 | - |
| - | `latitude` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:32 | - |
| - | `longitude` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:33 | - |
| IP address of the visitor | `ip` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_sign:34 | - |
| Inalterability Hash | `log_hash` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_sign:35 | - |
| User token | `token` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:36 | - |
| Action Performed | `action` | Selection | Tùy chỉnh Xboss | True | - | - | - | `create` = Creation; `open` = View/Download; `save` = Save; `sign` = Signature; `refuse` = Refuse; `cancel` = Cancel; `update_mail` = Mail Update; `update` = Update | xb_sign:39 | - |
| State of the request on action log | `request_state` | Selection | Tùy chỉnh Xboss | True | - | - | - | `shared` = Shared; `sent` = Before Signature; `signed` = After Signature; `refused` = Refused Signature; `canceled` = Canceled; `expired` = Expired | xb_sign:53 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `ip` | create_override | - | xb_sign |
| `log_date` | field_default | fields.Datetime.now | xb_sign |
| `log_date` | create_override | - | xb_sign |
| `log_hash` | create_override | - | xb_sign |
| `user_id` | create_override | - | xb_sign |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_never` | - | Log history of sign requests cannot be deleted! | xb_sign/models/sign_log.py:68 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_document_integrity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_log.py:128 | Không | - | - | - | - | - | - | gọi _get_or_check_hash |

### `_compute_string_to_hash`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_log.py:117 | Không | - | field, str(item_value.id) | - | - | - | - | - |

### `_get_or_check_hash`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_log.py:97 | Không | - | - | - | - | 1 | - | gọi _compute_string_to_hash |

### `_prepare_vals_from_item`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_log.py:142 | Không | - | - | - | - | - | - | - |

### `_prepare_vals_from_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_log.py:162 | Không | - | - | - | - | - | - | - |

### `_unlink_never`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_log.py:68 | Không | - | - | - | - | - | Log history of sign requests cannot be deleted! | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_log.py:72 | Có | 10/0 | ip, log_date, log_hash, user_id | tạo ? | - | - | - | gọi _get_or_check_hash,_prepare_vals_from_item,_prepare_vals_from_request |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_log.py:64 | Không | - | - | - | - | - | Log history of sign requests cannot be modified! | **ghi đè không super** |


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
| ir_rule_sign_log_group_sign_user | sign.log: group_sign_user: Read sign logs | ['\|', ('sign_request_id.message_partner_ids', 'in', user.partner_id.ids), '\|', ('sign_request_id.request_item_ids.partner_id', 'in', user.partner_id.ids), ('sign_request_id.create_uid', '=', user.id | ['xb_sign.group_sign_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_sign |
| ir_rule_sign_log_group_sign_manager | sign.log: group_sign_manager: Read sign logs | [(1, '=', 1)] | ['xb_sign.group_sign_manager'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_sign |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_sign_user` | R--- | xb_sign |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_sign.group_sign_user` | User: Own Templates | base.group_user |
| `xb_sign.group_sign_manager` | Administrator | xb_sign.group_sign_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_sign/models/sign_log.py:64 write | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_sign/models/sign_log.py:97 _get_or_check_hash | Chạy quyền hệ thống (1 chỗ) |
| todo_debug | Thấp | xb_sign/models/sign_log.py:128 _check_document_integrity | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_sign/models/sign_log.py:23 | Trường sign_request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_log.py:24 | Trường sign_request_item_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_log.py:26 | Trường user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_log.py:35 | Trường log_hash không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_log.py:36 | Trường token không có trên view nào đã quét |
