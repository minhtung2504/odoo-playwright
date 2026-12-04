# Hồ sơ kỹ thuật: `material.requisition`

Mô tả: Material Requisotion (MR)  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Material Requisotion (MR)

## Số liệu

- Trường: 11 (Xboss 11, chuẩn bị sửa 0)
- Hàm: 9 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 4 (Xboss 4); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_material_requisition | Tùy chỉnh Xboss | define | models/material_requisition.py:11 |
| xb_material_requisition_approval | Tùy chỉnh Xboss | extend | models/material_requisition.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | - | True | / | - | - | xb_material_requisition:16 | - |
| Request by | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user | - | res.users | xb_material_requisition:17 | - |
| - | `destination_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.location | xb_material_requisition:22 | - |
| Source Locations | `location_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | stock.location | xb_material_requisition:23 | - |
| - | `can_edit_locations` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_edit_locations` | - | xb_material_requisition:25 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | - | new | - | `new` = New; `sent` = Sent; `approved` = Approved; `in_progress` = In Progress; `done` = Done | xb_material_requisition:26 | - |
| Material Requisition Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | material.requisition.line | xb_material_requisition:31 | - |
| - | `lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_lines_count` | - | xb_material_requisition:32 | - |
| - | `transfer_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_transfer_count` | - | xb_material_requisition:33 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_material_requisition:34 | - |
| Approval Request | `approval_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | approval.request | xb_material_requisition_approval:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `can_edit_locations` | compute | ['user_id'] | xb_material_requisition |
| `company_id` | field_default | lambda self: self.env.company | xb_material_requisition |
| `lines_count` | compute | - | xb_material_requisition |
| `name` | field_default | / | xb_material_requisition |
| `name` | create_override | - | xb_material_requisition |
| `state` | field_default | new | xb_material_requisition |
| `state` | create_override | - | xb_material_requisition_approval |
| `transfer_count` | compute | - | xb_material_requisition |
| `user_id` | field_default | lambda self: self.env.user | xb_material_requisition |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `can_edit_locations` | `_compute_can_edit_locations` | Không | user_id | xb_material_requisition/models/material_requisition.py:55 |
| `lines_count` | `_compute_lines_count` | Không | - | xb_material_requisition/models/material_requisition.py:46 |
| `transfer_count` | `_compute_transfer_count` | Không | - | xb_material_requisition/models/material_requisition.py:50 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Import Material Items | `action_open_import_wizard` | object | state not in ['new', 'sent'] | - | - | xb_material_requisition |
| Create Transfer | `action_create_transfer` | object | state != 'in_progress' | - | - | xb_material_requisition |
| - | `action_view_material_lines` | object | not line_ids | - | - | xb_material_requisition |
| - | `action_view_transfers` | object | transfer_count == 0 | - | - | xb_material_requisition |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:37 | Có | 1/0 | name | tạo ? | - | - | - | số CT material.requisition.code |
| 2 | xb_material_requisition_approval | Tùy chỉnh Xboss | models/material_requisition.py:10 | Có | 0/3 | state | tạo ? | - | - | - | - |

### `_compute_can_edit_locations`
Decorator: `api.depends('user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:55 | Không | - | can_edit_locations | - | - | - | - | - |

### `_compute_lines_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:46 | Không | - | lines_count | - | - | - | - | - |

### `_compute_transfer_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:50 | Không | - | transfer_count | - | - | - | - | - |

### `_valid_field_parameter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:43 | Có | 0/0 | - | - | - | - | - | - |

### `action_create_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:73 | Không | - | - | tạo create.transfer.for.material.lines | - | - | - | mở create.transfer.for.material.lines |

### `action_open_import_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:103 | Không | - | - | tạo import.materila.csv | - | - | - | mở import.materila.csv |

### `action_view_material_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:61 | Không | - | - | - | - | - | - | ref xb_material_requisition.material_requisition_line_form_view; mở material.requisition.line |

### `action_view_transfers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition | Tùy chỉnh Xboss | models/material_requisition.py:90 | Không | - | - | - | - | - | - | mở stock.picking |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| material_requisition_action | Material Requisitions | tree,form | - | - | xb_material_requisition |
| create_material_requisition_action | Create Material Requisition Request | form | - | - | xb_material_requisition_approval |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| material_requisition | Material Requisitions | material_requisition_main | - | xb_material_requisition |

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
| material_requisition_multi_company | Material Requisition Multi-company | [('company_id', 'in', company_ids)] | - | - | xb_material_requisition |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWC- | xb_material_requisition |
| `xb_material_requisition.group_material_requisition_officer` | RWCD | xb_material_requisition |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `xb_material_requisition.group_material_requisition_officer` | Procurement Officer | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_material_requisition/models/material_requisition.py:61 action_view_material_lines | Tham chiếu cứng: xb_material_requisition.material_requisition_line_form_view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Import Material Items

- Điểm vào: Import Material Items (hàm action_open_import_wizard)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_material_requisition (models/material_requisition.py:103), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: import.materila.csv
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create Transfer

- Điểm vào: Create Transfer (hàm action_create_transfer)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_material_requisition (models/material_requisition.py:73), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: create.transfer.for.material.lines
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_transfers

- Điểm vào: action_view_transfers (hàm action_view_transfers)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_material_requisition (models/material_requisition.py:90), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_material_lines

- Điểm vào: action_view_material_lines (hàm action_view_material_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_material_requisition (models/material_requisition.py:61), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_material_requisition (models/material_requisition.py:37), Tùy chỉnh Xboss, gọi super
  2. xb_material_requisition_approval (models/material_requisition.py:10), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
