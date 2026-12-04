# Hồ sơ kỹ thuật: `request.appraisal`

Mô tả: Request an Appraisal  
Loại: transient  
Kế thừa: `mail.composer.mixin`  
Thuộc tính: _description=Request an Appraisal

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 7 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_appraisal | Tùy chỉnh Xboss | define | wizard/request_appraisal.py:13 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `appraisal_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.appraisal | xb_hr_appraisal:60 | - |
| User Contents | `user_body` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:61 | - |
| Author | `author_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user.partner_id.id | - | res.partner | xb_hr_appraisal:62 | - |
| Appraisal Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_appraisal:66 | - |
| Recipients | `recipient_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | - | res.partner | xb_hr_appraisal:67 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `appraisal_id` | default_get | - | xb_hr_appraisal |
| `author_id` | field_default | lambda self: self.env.user.partner_id.id | xb_hr_appraisal |
| `employee_id` | default_get | - | xb_hr_appraisal |
| `recipient_ids` | default_get | - | xb_hr_appraisal |
| `template_id` | default_get | - | xb_hr_appraisal |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Send | `action_invite` | object | - | - | - | xb_hr_appraisal |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_body`
Decorator: `api.depends('template_id', 'recipient_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | wizard/request_appraisal.py:81 | Không | - | - | - | - | 1 | - | - |

### `_compute_can_edit_body`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | wizard/request_appraisal.py:104 | Không | - | - | - | - | - | - | - |

### `_compute_render_model`
Decorator: `api.depends('subject')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | wizard/request_appraisal.py:111 | Không | - | - | - | - | - | - | - |

### `_compute_subject`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | wizard/request_appraisal.py:70 | Không | - | - | - | - | 1 | - | - |

### `_get_recipients`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | wizard/request_appraisal.py:46 | Không | - | - | - | - | 1 | - | - |

### `action_invite`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | wizard/request_appraisal.py:114 | Không | - | - | - | - | - | - | message_post; mở hr.appraisal |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | wizard/request_appraisal.py:19 | Có | 0/3 | appraisal_id, employee_id, recipient_ids, template_id | - | - | - | - | ref xb_hr_appraisal.mail_template_appraisal_request,xb_hr_appraisal.mail_template_appraisal_request_from_employee,xb_hr_appraisal.mail_template_appraisal_request; gọi _get_recipients |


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
| `base.group_user` | RWC- | xb_hr_appraisal |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_hr_appraisal/wizard/request_appraisal.py:19 default_get | Tham chiếu cứng: xb_hr_appraisal.mail_template_appraisal_request, xb_hr_appraisal.mail_template_appraisal_request_from_employee, xb_hr_appraisal.mail_template_appraisal_request |
| sudo | Trung bình | xb_hr_appraisal/wizard/request_appraisal.py:46 _get_recipients | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal/wizard/request_appraisal.py:70 _compute_subject | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal/wizard/request_appraisal.py:81 _compute_body | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_hr_appraisal/wizard/request_appraisal.py:60 | Trường appraisal_id không có trên view nào đã quét |
