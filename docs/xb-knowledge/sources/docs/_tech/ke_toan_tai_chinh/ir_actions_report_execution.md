# Hồ sơ kỹ thuật: `ir.actions.report.execution`

Mô tả: Asynchronous Printing  
Loại: transient  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Asynchronous Printing, _rec_name=create_date, _order=create_date desc

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 8 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 9, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_report | Tùy chỉnh Xboss | define | models/ir_actions_report_execution.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Report | `report_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | ir.actions.report | xb_report:19 | - |
| - | `arguments` | Text | Tùy chỉnh Xboss | - | True | - | - | - | xb_report:24 | - |
| - | `context` | Text | Tùy chỉnh Xboss | - | True | - | - | - | xb_report:25 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | True | True | draft | - | `draft` = Draft; `done` = Done | xb_report:26 | - |
| Time | `time` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_report:32 | - |
| Attachment | `attachment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_get_attachment` | ir.attachment | xb_report:33 | - |
| User Following | `user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_report:36 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `attachment_id` | compute | ['state'] | xb_report |
| `state` | field_default | draft | xb_report |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `attachment_id` | `_get_attachment` | Không | state | xb_report/models/ir_actions_report_execution.py:39 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_eval_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/ir_actions_report_execution.py:82 | Không | - | - | - | - | - | - | - |

### `_get_attachment`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/ir_actions_report_execution.py:39 | Không | - | attachment_id | - | - | - | - | - |

### `_get_channel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/ir_actions_report_execution.py:110 | Không | - | - | tạo discuss.channel | - | 1 | - | gọi _get_system_user |

### `_get_message_post_arguments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/ir_actions_report_execution.py:100 | Không | - | - | - | - | - | - | - |

### `_get_system_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/ir_actions_report_execution.py:143 | Không | - | - | - | - | - | - | ref base.group_system |

### `_send_notification`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/ir_actions_report_execution.py:93 | Không | - | - | - | - | - | - | message_post; gọi _get_channel,_get_message_post_arguments |

### `auto_print_report`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/ir_actions_report_execution.py:47 | Không | - | - | - | - | - | - | - |

### `print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/ir_actions_report_execution.py:52 | Không | - | state, time | - | - | 1 | - | gọi _eval_context |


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
| `base.group_system` | RWCD | xb_report |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `mail.base.group_system` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_report/models/ir_actions_report_execution.py:52 print_report | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_report/models/ir_actions_report_execution.py:110 _get_channel | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_report/models/ir_actions_report_execution.py:143 _get_system_user | Tham chiếu cứng: base.group_system |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:17 | Trường create_uid không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:18 | Trường create_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:19 | Trường report_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:24 | Trường arguments không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:25 | Trường context không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:26 | Trường state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:32 | Trường time không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:33 | Trường attachment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_report/models/ir_actions_report_execution.py:36 | Trường user_ids không có trên view nào đã quét |
