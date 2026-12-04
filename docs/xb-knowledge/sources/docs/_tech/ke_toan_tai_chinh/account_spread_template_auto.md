# Hồ sơ kỹ thuật: `account.spread.template.auto`

Mô tả: Auto create spread, based on product/account/analytic  
Loại: model  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Auto create spread, based on product/account/analytic

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account_spread_cost_revenue | Tùy chỉnh Xboss | define | models/account_spread_template.py:159 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Spread Template | `template_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.spread.template | account_spread_cost_revenue:164 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `template_id.company_id` | - | account_spread_cost_revenue:171 | - |
| - | `name` | Char | Tùy chỉnh Xboss | True | - | / | - | - | account_spread_cost_revenue:175 | - |
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | account_spread_cost_revenue:179 | - |
| Account | `account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | account_spread_cost_revenue:183 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | template_id.company_id | - |
| `name` | field_default | / | account_spread_cost_revenue |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| account_spread_template_auto_multi_company_rule | Account Spread Tempalte Auto multi-company | ['\|',('company_id','=',False),('company_id', 'in', company_ids)] | - | - | account_spread_cost_revenue |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_manager` | RWCD | account_spread_cost_revenue |
| `account.group_account_invoice` | R--- | account_spread_cost_revenue |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_spread_template.py:164 | Trường template_id không có trên view nào đã quét |
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_spread_template.py:171 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_spread_template.py:175 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_spread_template.py:179 | Trường product_id không có trên view nào đã quét |
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_spread_template.py:183 | Trường account_id không có trên view nào đã quét |
