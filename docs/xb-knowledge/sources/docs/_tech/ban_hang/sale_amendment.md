# Hồ sơ kỹ thuật: `sale.amendment`

Mô tả: Sale Contract Amendment  
Loại: model  
Kế thừa: `contract.amendment.abstract`  
Thuộc tính: _description=Sale Contract Amendment, _order=version_number desc, _rec_name=name

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 11 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 1; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 4, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sale_amendment | Tùy chỉnh Xboss | define | models/sale_amendment.py:9 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Root Sale Order | `order_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sale.order | xb_sale_amendment:17 | - |
| Change Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.amendment.line | xb_sale_amendment:24 | - |
| Related stock transfers | `picking_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | stock.picking | xb_sale_amendment:29 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.currency_id` | res.currency | xb_sale_amendment:38 | - |
| Root Contract | `contract_ref_no` | Char | Tùy chỉnh Xboss | - | - | - | related `order_id.contract_ref_no` | - | xb_sale_amendment:43 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `contract_ref_no` | related | order_id.contract_ref_no | - |
| `currency_id` | related | order_id.currency_id | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm Amendment | `action_confirm` | object | state != 'draft' | - | Confirming will update the root Sale Order and create stock transfers. Are you sure? | xb_sale_amendment |
| Cancel | `action_cancel` | object | state != 'draft' | - | - | xb_sale_amendment |
| Reset to Draft | `action_reset_draft` | object | state != 'cancelled' | - | - | xb_sale_amendment |
| Import lines | `action_open_import_wizard` | object | state != 'draft' | - | - | xb_sale_amendment |
| 🖨️ Print Amendment | `action_print_amendment` | object | - | - | - | xb_sale_amendment |
| - | `action_view_pickings` | object | picking_count == 0 | - | - | xb_sale_amendment |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_amendment_after_apply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:147 | Không | - | - | - | - | - | - | gọi _create_stock_moves |

### `_amendment_config`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:48 | Không | - | - | - | - | - | - | - |

### `_amendment_confirm_extra_checks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:84 | Có | 0/14 | - | - | 2 | - | The amendment must have at least one product line.; The amendment must have at least one change line.; Product "%s": new quantity (%.2f) cannot be less than delivered quantity (%.2f).; You cannot amen | - |

### `_create_additional_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:181 | Không | - | - | tạo stock.picking | - | - | The Sale Order has no warehouse. | - |

### `_create_return_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:254 | Không | - | note, origin | tạo stock.return.picking | - | - | - | - |

### `_create_stock_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:150 | Không | - | picking_ids | - | - | - | - | gọi _create_additional_picking,_handle_qty_decrease |

### `_handle_qty_decrease`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:219 | Không | - | product_uom_qty | - | - | - | - | gọi _create_return_picking |

### `_take_snapshot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:63 | Không | - | - | - | - | - | - | - |

### `_take_snapshot_after`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:80 | Không | - | - | - | - | - | - | gọi _take_snapshot |

### `_take_snapshot_before`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:76 | Không | - | - | - | - | - | - | gọi _take_snapshot |

### `action_print_amendment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_amendment.py:59 | Không | - | - | - | - | - | - | ref xb_sale_amendment.action_report_sale_amendment |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_sale_amendment | Contract Amendment | list,form | - | - | xb_sale_amendment |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_sale_amendment | Contract Amendment | sale.sale_menu_root | - | xb_sale_amendment |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_sale_amendment | Contract Amendment | qweb-pdf | xb_sale_amendment.report_sale_amendment_document | base.paperformat_euro | xb_sale_amendment |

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
| `sales_team.group_sale_salesman` | RWC- | xb_sale_amendment |
| `sales_team.group_sale_manager` | RWCD | xb_sale_amendment |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_sale_amendment/models/sale_amendment.py:84 _amendment_confirm_extra_checks | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| env_ref | Trung bình | xb_sale_amendment/models/sale_amendment.py:59 action_print_amendment | Tham chiếu cứng: xb_sale_amendment.action_report_sale_amendment |
| sensitive_button_no_group | Trung bình | xb_sale_amendment/views/sale_amendment_views.xml view_sale_amendment_form | Nút Confirm Amendment (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_sale_amendment/views/sale_amendment_views.xml view_sale_amendment_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_sale_amendment/views/sale_amendment_views.xml view_sale_amendment_form | Nút Reset to Draft (action_reset_draft) không giới hạn nhóm trên view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### 🖨️ Print Amendment

- Điểm vào: 🖨️ Print Amendment (hàm action_print_amendment)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_sale_amendment (models/sale_amendment.py:59), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
