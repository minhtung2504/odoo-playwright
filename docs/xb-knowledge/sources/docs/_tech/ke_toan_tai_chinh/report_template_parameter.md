# Hồ sơ kỹ thuật: `report.template.parameter`

Mô tả: Report Template Parameter  
Loại: model  
Thuộc tính: _description=Report Template Parameter, _rec_name=name

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_report | Tùy chỉnh Xboss | define | models/report_template_parameter.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Model/Key | `key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:9 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:10 | - |
| Model | `model_filter` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:11 | - |
| - | `template_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | report.template.config | xb_report:12 | - |
| Description | `description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `model_filter` | action_context | 'general' | xb_report action_config_template_report_parameter |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `unique_key` | unique (key) | Key must be unique | xb_report/models/report_template_parameter.py:3 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Remove All | `action_unlink` | object | - | - | - | xb_report |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/report_template_parameter.py:15 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_config_template_report_parameter | Config Template Parameter | tree,form | - | {'default_model_filter': 'general'} | xb_report |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_parameter | Parameter | menu_report_contract_template_parameter | - | xb_report |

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
| `base.group_user` | RWCD | xb_report |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_report/views/report_template_parameter.xml config_template_report_parameter_form_view | Nút Remove All (action_unlink) không giới hạn nhóm trên view |
