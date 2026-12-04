# Hồ sơ kỹ thuật: `purchase.amendment`

Mô tả: Purchase Contract Amendment  
Loại: model  
Kế thừa: `contract.amendment.abstract`  
Thuộc tính: _description=Purchase Contract Amendment, _order=version_number desc, _rec_name=name

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 9 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 1; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 4, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_purchase_amendment | Tùy chỉnh Xboss | define | models/purchase_amendment.py:9 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Root Purchase Order | `order_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | purchase.order | xb_purchase_amendment:17 | - |
| Change Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.amendment.line | xb_purchase_amendment:24 | - |
| Related stock transfers | `picking_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | stock.picking | xb_purchase_amendment:29 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.currency_id` | res.currency | xb_purchase_amendment:37 | - |
| Root Contract | `contract_ref_no` | Char | Tùy chỉnh Xboss | - | - | - | related `order_id.contract_ref_no` | - | xb_purchase_amendment:42 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `contract_ref_no` | related | order_id.contract_ref_no | - |
| `currency_id` | related | order_id.currency_id | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm Amendment | `action_confirm` | object | state != 'draft' | - | Confirming will update the root Purchase Order and sync receipts (Odoo standard). Continue? | xb_purchase_amendment |
| Cancel | `action_cancel` | object | state != 'draft' | - | - | xb_purchase_amendment |
| Reset to Draft | `action_reset_draft` | object | state != 'cancelled' | - | - | xb_purchase_amendment |
| Import lines | `action_open_import_wizard` | object | state != 'draft' | - | - | xb_purchase_amendment |
| Print Amendment | `action_print_amendment` | object | - | - | - | xb_purchase_amendment |
| - | `action_view_pickings` | object | picking_count == 0 | - | - | xb_purchase_amendment |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_amendment_after_apply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:148 | Không | - | - | - | - | - | - | gọi _link_order_pickings |

### `_amendment_config`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:47 | Không | - | - | - | - | - | - | - |

### `_amendment_confirm_extra_checks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:88 | Có | 0/14 | - | - | 2 | - | The amendment must have at least one product line.; The amendment must have at least one change line.; Product "%s": new quantity (%.2f) cannot be less than received quantity (%.2f).; You cannot amend | - |

### `_amendment_default_product_uom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:60 | Không | - | - | - | - | - | - | - |

### `_link_order_pickings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:151 | Không | - | picking_ids | - | - | - | - | - |

### `_take_snapshot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:67 | Không | - | - | - | - | - | - | - |

### `_take_snapshot_after`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:84 | Không | - | - | - | - | - | - | gọi _take_snapshot |

### `_take_snapshot_before`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:80 | Không | - | - | - | - | - | - | gọi _take_snapshot |

### `action_print_amendment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_amendment.py:63 | Không | - | - | - | - | - | - | ref xb_purchase_amendment.action_report_purchase_amendment |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_purchase_amendment | Purchase Amendment | list,form | - | - | xb_purchase_amendment |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_purchase_amendment | Purchase Amendment | purchase.menu_purchase_root | - | xb_purchase_amendment |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_purchase_amendment | Purchase addendum | qweb-pdf | xb_purchase_amendment.report_purchase_amendment_document | base.paperformat_euro | xb_purchase_amendment |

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
| `purchase.group_purchase_user` | RWC- | xb_purchase_amendment |
| `purchase.group_purchase_manager` | RWCD | xb_purchase_amendment |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_purchase_amendment/models/purchase_amendment.py:88 _amendment_confirm_extra_checks | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| env_ref | Trung bình | xb_purchase_amendment/models/purchase_amendment.py:63 action_print_amendment | Tham chiếu cứng: xb_purchase_amendment.action_report_purchase_amendment |
| sensitive_button_no_group | Trung bình | xb_purchase_amendment/views/purchase_amendment_views.xml view_purchase_amendment_form | Nút Confirm Amendment (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_purchase_amendment/views/purchase_amendment_views.xml view_purchase_amendment_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_purchase_amendment/views/purchase_amendment_views.xml view_purchase_amendment_form | Nút Reset to Draft (action_reset_draft) không giới hạn nhóm trên view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Print Amendment

- Điểm vào: Print Amendment (hàm action_print_amendment)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_purchase_amendment (models/purchase_amendment.py:63), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
