# Hồ sơ kỹ thuật: `document.user.access.request`

Mô tả: Document User Access Request  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Document User Access Request, _rec_name=code

## Số liệu

- Trường: 18 (Xboss 18, chuẩn bị sửa 0)
- Hàm: 23 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 7 (Xboss 7); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| cc1_document | Tùy chỉnh Xboss | define | models/document_user_access_request.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Code | `code` | Char | Tùy chỉnh Xboss | - | True | - | - | - | cc1_document:12 | - |
| Documents | `document_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | - | document.document | cc1_document:13 | - |
| Extra Documents | `extra_document_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_extra_document_ids` (lưu) | document.document | cc1_document:16 | - |
| Requester | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user | - | res.users | cc1_document:26 | - |
| Supporter | `supporter_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_document:27 | - |
| People in charge | `people_in_charge_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_document:28 | - |
| Request Date | `request_date` | Date | Tùy chỉnh Xboss | - | - | lambda self: fields.date.today() | - | - | cc1_document:29 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `submitted` = Submitted; `approved` = Approved; `rejected` = Rejected; `canceled` = Canceled | cc1_document:31 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_document:40 | - |
| Transfers | `document_transfer_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.transfer | cc1_document:41 | - |
| - | `document_transfer_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_transfer_count` (lưu) | - | cc1_document:42 | - |
| Users Access | `document_user_access_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | document.user.access | cc1_document:43 | - |
| - | `document_user_access_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_user_access_count` (lưu) | - | cc1_document:44 | - |
| Need Access | `need_access` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_document:45 | - |
| Need Transfer | `need_transfer` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_document:46 | - |
| Can Adjust Access | `can_adjust_access` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_adjust_access` | - | cc1_document:47 | - |
| Document Request Domain | `document_request_domain` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_request_domain` | - | cc1_document:48 | - |
| Share as | `share_option` | Selection | Tùy chỉnh Xboss | - | - | writer | - | `reader` = Viewer; `writer` = Editor | cc1_document:49 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `can_adjust_access` | compute | ['people_in_charge_ids'] | cc1_document |
| `code` | create_override | - | cc1_document |
| `document_request_domain` | compute | ['people_in_charge_ids', 'need_transfer'] | cc1_document |
| `document_transfer_count` | compute | ['document_transfer_ids'] | cc1_document |
| `document_user_access_count` | compute | ['document_user_access_ids'] | cc1_document |
| `extra_document_ids` | compute | ['document_ids', 'document_transfer_ids.line_ids.document_id', 'document_user_access_ids.document_ids'] | cc1_document |
| `need_transfer` | action_context | True | cc1_document document_user_access_request_action_view |
| `need_transfer` | action_context | True | cc1_document document_user_access_request_action_view_approved |
| `people_in_charge_ids` | onchange | ['document_ids'] | cc1_document _onchange_document_ids |
| `request_date` | field_default | lambda self: fields.date.today() | cc1_document |
| `share_option` | field_default | writer | cc1_document |
| `state` | field_default | draft | cc1_document |
| `user_id` | field_default | lambda self: self.env.user | cc1_document |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_document_ids` | document_ids | people_in_charge_ids | cc1_document/models/document_user_access_request.py:94 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `extra_document_ids` | `_compute_extra_document_ids` | Có | document_ids, document_transfer_ids.line_ids.document_id, document_user_access_ids.document_ids | cc1_document/models/document_user_access_request.py:89 |
| `document_transfer_count` | `_compute_document_transfer_count` | Có | document_transfer_ids | cc1_document/models/document_user_access_request.py:65 |
| `document_user_access_count` | `_compute_document_user_access_count` | Có | document_user_access_ids | cc1_document/models/document_user_access_request.py:70 |
| `can_adjust_access` | `_compute_can_adjust_access` | Không | people_in_charge_ids | cc1_document/models/document_user_access_request.py:83 |
| `document_request_domain` | `_compute_document_request_domain` | Không | people_in_charge_ids, need_transfer | cc1_document/models/document_user_access_request.py:75 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_request_is_access_or_transfer` | need_access, need_transfer | The request must choose at least one option (either access or lend) | cc1_document/models/document_user_access_request.py:59 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | state != 'draft' | - | - | cc1_document |
| Approve | `action_approve` | object | True | - | - | cc1_document |
| Reject | `action_reject` | object | True | - | - | cc1_document |
| Generate Lend | `action_make_new_request_transfer` | object | not can_adjust_access or not need_transfer or state != 'approved' | - | - | cc1_document |
| Generate Access | `action_make_new_request_access` | object | not can_adjust_access or not need_access or state != 'approved' | - | - | cc1_document |
| - | `action_view_request_transfers` | object | not need_transfer | - | - | cc1_document |
| - | `action_view_request_users_access` | object | not need_access | - | - | cc1_document |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_request_is_access_or_transfer`
Decorator: `api.constrains('need_access', 'need_transfer')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:59 | Không | - | - | - | - | - | The request must choose at least one option (either access or lend) | - |

### `_compute_can_adjust_access`
Decorator: `api.depends('people_in_charge_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:83 | Không | - | can_adjust_access | - | - | - | - | - |

### `_compute_document_request_domain`
Decorator: `api.depends('people_in_charge_ids', 'need_transfer')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:75 | Không | - | document_request_domain | - | - | - | - | - |

### `_compute_document_transfer_count`
Decorator: `api.depends('document_transfer_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:65 | Không | - | document_transfer_count | - | - | - | - | - |

### `_compute_document_user_access_count`
Decorator: `api.depends('document_user_access_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:70 | Không | - | document_user_access_count | - | - | - | - | - |

### `_compute_extra_document_ids`
Decorator: `api.depends('document_ids', 'document_transfer_ids.line_ids.document_id', 'document_user_access_ids.document_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:89 | Không | - | extra_document_ids | - | - | - | - | - |

### `_generate_request_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:143 | Không | - | - | tạo document.user.access | - | 1 | - | activity_schedule |

### `_generate_request_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:124 | Không | - | line_ids, sender_id | tạo document.transfer; tạo document.transfer | - | 2 | - | activity_schedule; gọi _get_default_transfer_lend_lines,_get_generated_transfer_lend_vals |

### `_get_default_transfer_lend_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:105 | Không | - | - | - | - | - | - | - |

### `_get_generated_transfer_lend_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:114 | Không | - | - | - | - | - | - | - |

### `_onchange_document_ids`
Decorator: `api.onchange('document_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:94 | Không | - | people_in_charge_ids | - | - | - | - | - |

### `_restore_or_rollback_approved_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:235 | Không | - | state | - | - | 1 | The document request has been locked either by lending or by approving access. | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:226 | Không | - | state | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:232 | Không | - | state | - | - | - | - | - |

### `action_make_new_request_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:194 | Không | - | create, default_request_user_id, default_share_option, default_transfer_line_ids | - | - | - | - | gọi action_view_request_users_access |

### `action_make_new_request_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:158 | Không | - | default_access_request_id, default_owner_id, default_receiver_id, default_sender_id | - | - | - | - | - |

### `action_reject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:229 | Không | - | state | - | - | - | - | - |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:222 | Không | - | state | - | - | - | - | gọi validate_info |

### `action_view_request_transfers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:171 | Không | - | create | - | - | - | - | - |

### `action_view_request_users_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:182 | Không | - | create, default_access_request_id | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:98 | Có | 1/0 | code | tạo ? | - | - | - | số CT document.user.access.request |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:253 | Có | 1/0 | - | - | - | - | You can only delete a draft request ! | - |

### `validate_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_document | Tùy chỉnh Xboss | models/document_user_access_request.py:214 | Không | - | - | - | - | - | Please select at least one document or people in charge; Can not find employee for %s | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| document_user_access_request_action_view | Document Request | tree,form | [] | {'default_need_transfer': True, 'search_default_filter_my_request': 1} | cc1_document |
| document_user_access_request_action_view_approved | Request Approved | tree,form | [('state', '=', 'approved')] | {'default_need_transfer': True, 'create': False, 'search_default_filter_my_related_request': 1} | cc1_document |
| document_user_access_request_action_request | Document Request | form | [] | {} | cc1_document |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| document_user_access_request_menu | Make Request | document_user_access_request_menu_root | - | cc1_document |
| document_user_access_request_menu_in_process | Request In Process | document_user_access_request_menu_root | - | cc1_document |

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
| document_user_access_request_rule_follower | Document access request: followers | [('message_partner_ids', 'child_of', [user.commercial_partner_id.id])] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_document |
| document_user_access_request_rule_view_subordinate | Document access request: view subordinate | [('user_id.employee_ids.parent_id', 'in', [user.employee_id.id])] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | cc1_document |
| document_user_access_request_rule_people_in_request | Document access request: people in request | ['\|', '\|', ('create_uid', '=', user.id), ('user_id', '=', user.id), ('people_in_charge_ids', '=', user.id)] | ['base.group_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_document |
| document_user_access_request_rule_manager | Document access request: manager | [(1, '=', 1)] | ['xb_document_base.document_group_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | cc1_document |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| document.user.access.request | Document User Access Request | DUAR | 5 | - | cc1_document |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | cc1_document |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `xb_document_base.document_group_user` | Officer | base.group_user |
| `project.base.group_user` | - | group_project_milestone |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | cc1_document/models/document_user_access_request.py:124 _generate_request_transfer | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | cc1_document/models/document_user_access_request.py:143 _generate_request_access | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_document/models/document_user_access_request.py:235 _restore_or_rollback_approved_request | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | cc1_document/views/document_user_access_request.xml document_user_access_request_view_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | cc1_document/models/document_user_access_request.py:27 | Trường supporter_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_document/models/document_user_access_request.py:41 | Trường document_transfer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_document/models/document_user_access_request.py:43 | Trường document_user_access_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### action_view_request_users_access

- Điểm vào: action_view_request_users_access (hàm action_view_request_users_access)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_document (models/document_user_access_request.py:182), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_request_transfers

- Điểm vào: action_view_request_transfers (hàm action_view_request_transfers)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_document (models/document_user_access_request.py:171), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Submit

- Điểm vào: Submit (hàm action_submit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_document (models/document_user_access_request.py:222), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: validate_info
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reject

- Điểm vào: Reject (hàm action_reject)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_document (models/document_user_access_request.py:229), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Generate Lend

- Điểm vào: Generate Lend (hàm action_make_new_request_transfer)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_document (models/document_user_access_request.py:158), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Generate Access

- Điểm vào: Generate Access (hàm action_make_new_request_access)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_document (models/document_user_access_request.py:194), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_view_request_users_access
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_document (models/document_user_access_request.py:226), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Xóa

- Điểm vào: Xóa (hàm unlink)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_document (models/document_user_access_request.py:253), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You can only delete a draft request !
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
