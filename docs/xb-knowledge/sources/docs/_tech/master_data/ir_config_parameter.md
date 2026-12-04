# Hồ sơ kỹ thuật: `ir.config_parameter`

Mô tả: System Parameter  
Loại: model  
Thuộc tính: _description=System Parameter, _rec_name=key, _order=key

## Số liệu

- Trường: 2 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 11 (ghi đè hàm chuẩn 3, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 1; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 4}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| base | Chuẩn Odoo | define | models/ir_config_parameter.py:29 |
| web_m2x_options | Tùy chỉnh Xboss | extend | models/ir_config_parameter.py:4 |
| auth_saml | Tùy chỉnh Xboss | extend | models/ir_config_parameter.py:11 |
| mail | Chuẩn Odoo | extend | models/ir_config_parameter.py:7 |
| auth_oauth | Chuẩn Odoo | extend | models/ir_config_parameter.py:7 |
| advanced_session_management | Tùy chỉnh Xboss | extend | models/res_config_settings.py:61 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `key` | Char | Chuẩn Odoo | True | - | - | - | - | base:37 | - |
| - | `value` | Text | Chuẩn Odoo | True | - | - | - | - | base:38 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `value` | create_override | - | mail |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `unlink_default_parameters` | - | You cannot delete the %s record. | base/models/ir_config_parameter.py:123 |
| SQL `key_uniq` | unique (key) | Key must be unique. | base/models/ir_config_parameter.py:29 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_config_parameter.py:106 | Có | 1/0 | - | tạo ? | - | - | - | - |
| 2 | auth_saml | Tùy chỉnh Xboss | models/ir_config_parameter.py:17 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | mail | Chuẩn Odoo | models/ir_config_parameter.py:101 | Có | 1/0 | value | tạo ? | - | - | - | gọi _sanitize_param_value |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_config_parameter.py:110 | Có | 2/0 | - | - | - | - | You cannot rename config parameters with keys %s | - |
| 2 | auth_saml | Tùy chỉnh Xboss | models/ir_config_parameter.py:24 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | mail | Chuẩn Odoo | models/ir_config_parameter.py:107 | Có | 1/0 | value | - | - | - | - | gọi _sanitize_param_value |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_config_parameter.py:45 | Không | - | - | - | - | 1 | - | - |
| 2 | auth_oauth | Chuẩn Odoo | models/ir_config_parameter.py:10 | Có | 0/1 | client_id | - | - | 1 | - | ref auth_oauth.provider_openerp |

### `set_param`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_config_parameter.py:82 | Không | - | value | tạo ? | - | - | - | gọi create |
| 2 | mail | Chuẩn Odoo | models/ir_config_parameter.py:76 | Có | 1/0 | - | - | - | - | - | ref base.group_user,mail.group_mail_template_editor |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_config_parameter.py:118 | Có | 1/0 | - | - | - | - | - | - |
| 2 | auth_saml | Tùy chỉnh Xboss | models/ir_config_parameter.py:31 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_param`
Decorator: `api.model`, `ormcache('key')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_config_parameter.py:73 | Không | - | - | - | 1 | - | - | - |

### `_sanitize_param_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/ir_config_parameter.py:94 | Không | - | - | - | - | - | - | - |

### `delete_record_ao`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | advanced_session_management | Tùy chỉnh Xboss | models/res_config_settings.py:64 | Không | - | - | - | - | - | - | - |

### `get_param`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_config_parameter.py:60 | Không | - | - | - | - | - | - | gọi _get_param |

### `get_web_m2x_options`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web_m2x_options | Tùy chỉnh Xboss | models/ir_config_parameter.py:8 | Không | - | - | - | - | 1 | - | - |

### `unlink_default_parameters`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/ir_config_parameter.py:123 | Không | - | - | - | - | - | You cannot delete the %s record. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| ir_config_list_action | System Parameters | - | - | - | base |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| ir_config_menu | System Parameters | menu_ir_property | - | base |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| enable_user_activity_log | Enable User Activity Log | 10 minutes | True | model.delete_record_ao() | advanced_session_management |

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
| `group_system` | RWCD | base |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `mail.base.group_system` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | web_m2x_options/models/ir_config_parameter.py:8 get_web_m2x_options | Chạy quyền hệ thống (1 chỗ) |
| overrides_core | Thông tin | auth_saml/models/ir_config_parameter.py:17 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | auth_saml/models/ir_config_parameter.py:24 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | auth_saml/models/ir_config_parameter.py:31 unlink | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | advanced_session_management/data/cron.xml | Cron Enable User Activity Log (10 minutes) |
