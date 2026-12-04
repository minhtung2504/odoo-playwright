# Hồ sơ kỹ thuật: `abstract.interest.invoicing.wizard`

Mô tả: Share business logics between Interest Invoicing Wizard  
Loại: abstract  
Thuộc tính: _description=Share business logics between Interest Invoicing Wizard

## Số liệu

- Trường: 0 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | wizard/abstract_interest_invoicing_wizard.py:7 |
| xb_bu_loan_management | Tùy chỉnh Xboss | extend | wizard/interest_invoicing_wizard.py:5 |
| xb_cc_loan_management | Tùy chỉnh Xboss | extend | wizard/interest_invoicing_wizard.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create & View Invoice | `create_invoices` | object | - | - | - | xb_loan_management |
| Create Invoices | `create_invoices` | object | - | - | - | xb_loan_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_invoice`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_interest_invoicing_wizard.py:20 | Không | - | - | - | - | - | No partner passed for invoicing interests; No company passed for invoicing interests; No currency passed for invoicing interests; No Journal found for interests invoicing. | gọi _get_invoice_type |
| 2 | xb_bu_loan_management | Tùy chỉnh Xboss | wizard/interest_invoicing_wizard.py:9 | Có | 0/2 | business_unit_id | - | - | - | - | - |
| 3 | xb_cc_loan_management | Tùy chỉnh Xboss | wizard/interest_invoicing_wizard.py:8 | Có | 0/2 | cost_center_id | - | - | - | - | - |

### `create_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_interest_invoicing_wizard.py:61 | Không | - | - | tạo ? | - | - | No interest line to invoice; You may not be able to invoice the interest line '%s' which is not in Confirmed state. Tips: massively confirmation action is available at Interest list views...; The inte | ref account.view_move_form; gọi _get_invoice_action_xml_id |
| 2 | xb_bu_loan_management | Tùy chỉnh Xboss | wizard/interest_invoicing_wizard.py:17 | Có | 3/0 | - | - | - | - | - | - |
| 3 | xb_cc_loan_management | Tùy chỉnh Xboss | wizard/interest_invoicing_wizard.py:20 | Có | 3/0 | - | - | - | - | - | - |

### `_get_interest_lines`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_interest_invoicing_wizard.py:12 | Không | - | - | - | - | - | - | - |

### `_get_invoice_action_xml_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_interest_invoicing_wizard.py:58 | Không | - | - | - | - | - | The method `_get_invoice_action_xml_id()` has not been implemented for the model '%s' | - |

### `_get_invoice_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_interest_invoicing_wizard.py:17 | Không | - | - | - | - | - | The method `_get_invoice_type()` has not been implemented for the model %s | - |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_loan_management/wizard/abstract_interest_invoicing_wizard.py:61 create_invoices | Tham chiếu cứng: account.view_move_form |
