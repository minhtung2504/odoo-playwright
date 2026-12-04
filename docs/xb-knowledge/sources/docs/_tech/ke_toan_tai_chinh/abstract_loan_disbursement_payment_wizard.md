# Hồ sơ kỹ thuật: `abstract.loan.disbursement.payment.wizard`

Mô tả: Loan Disbursement Payment Wizard Abstract  
Loại: abstract  
Kế thừa: `abstract.loan.payment`  
Thuộc tính: _description=Loan Disbursement Payment Wizard Abstract

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 10 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | wizard/abstract_loan_disbursement_payment_wizard.py:6 |
| xb_bu_loan_management | Tùy chỉnh Xboss | extend | wizard/loan_disbursement_payment_wizard.py:3 |
| xb_cc_loan_management | Tùy chỉnh Xboss | extend | wizard/loan_disbursement_payment_wizard.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_company` (lưu) | - | xb_loan_management:11 | - |
| Cost Center | `cost_center_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | cost.center | xb_cc_loan_management:6 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | compute | ['disbursement_ids.company_id'] | xb_loan_management |
| `cost_center_id` | default_get | - | xb_cc_loan_management |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_partner_id` | partner_id | - | xb_loan_management/wizard/abstract_loan_disbursement_payment_wizard.py:70 |
| `_onchange_amount` | amount | - | xb_loan_management/wizard/abstract_loan_disbursement_payment_wizard.py:84 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `company_id` | `_compute_company` | Có | disbursement_ids.company_id | xb_loan_management/wizard/abstract_loan_disbursement_payment_wizard.py:40 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_disbursement_ids` | disbursement_ids | You may not make payment for disbursements to multiple companies at once; The payment is for the company '%s' while the matched disbursement(s) belongs to another company (%s); You may not make payment for the disbursements that concerning multiple partners; You may not make payment for the disbursements that are in different currencies at once | xb_loan_management/wizard/abstract_loan_disbursement_payment_wizard.py:14 |
| `_check_amount_vs_disbursements` | disbursement_ids, amount | Payment Amount should not be greater than the total remaining amount of the selected disbursement(s) | xb_loan_management/wizard/abstract_loan_disbursement_payment_wizard.py:30 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Validate | `action_payment_create_and_match` | object | - | - | - | xb_loan_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_payment_create_and_match`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:74 | Không | - | - | tạo loan.disbursement.payment | - | - | Unable to disburse. Because there are no more loans to disburse | - |
| 2 | xb_bu_loan_management | Tùy chỉnh Xboss | wizard/loan_disbursement_payment_wizard.py:7 | Có | 3/0 | - | - | - | - | - | - |
| 3 | xb_cc_loan_management | Tùy chỉnh Xboss | wizard/loan_disbursement_payment_wizard.py:24 | Có | 2/0 | - | - | - | - | - | - |

### `_calculate_remaining_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:48 | Không | - | - | - | - | - | - | - |

### `_check_amount_vs_disbursements`
Decorator: `api.constrains('disbursement_ids', 'amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:30 | Không | - | - | - | - | - | Payment Amount should not be greater than the total remaining amount of the selected disbursement(s) | gọi _calculate_remaining_amount |

### `_check_disbursement_ids`
Decorator: `api.constrains('disbursement_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:14 | Không | - | - | - | - | - | You may not make payment for disbursements to multiple companies at once; The payment is for the company '%s' while the matched disbursement(s) belongs to another company (%s); You may not make paymen | - |

### `_compute_company`
Decorator: `api.depends('disbursement_ids.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:40 | Không | - | company_id | - | - | - | - | - |

### `_get_default_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:44 | Không | - | - | - | - | - | - | - |

### `_onchange_amount`
Decorator: `api.onchange('amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:84 | Không | - | - | - | - | - | - | - |

### `_onchange_disbursement_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:54 | Không | - | domain | - | - | - | - | gọi _calculate_remaining_amount |

### `_onchange_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | wizard/abstract_loan_disbursement_payment_wizard.py:70 | Không | - | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cc_loan_management | Tùy chỉnh Xboss | wizard/loan_disbursement_payment_wizard.py:9 | Có | 0/6 | cost_center_id | - | - | - | - | - |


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
| field_not_on_view | Thấp | xb_loan_management/wizard/abstract_loan_disbursement_payment_wizard.py:11 | Trường company_id không có trên view nào đã quét |
