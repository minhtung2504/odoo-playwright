# Hồ sơ kỹ thuật: `admin.region.payroll.contrib`

Mô tả: Administrative Region Payroll Contribution  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Administrative Region Payroll Contribution

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | define | models/admin_region_payroll_contrib.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Administrative Region | `administrative_region_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | administrative.region | xb_hr_payroll_administrative_region:9 | - |
| Payroll Contribution Type | `payroll_contribution_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.payroll.contribution.type | xb_hr_payroll_administrative_region:10 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `payroll_contribution_type_id.company_id` | - | xb_hr_payroll_administrative_region:11 | - |
| - | `country_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `administrative_region_id.country_id` | - | xb_hr_payroll_administrative_region:12 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | - | xb_hr_payroll_administrative_region:13 | - |
| Max. Contribution Base | `max_contribution_base` | Monetary | Tùy chỉnh Xboss | True | - | 0.0 | - | - | xb_hr_payroll_administrative_region:14 | - |
| Min. Contribution Base | `min_contribution_base` | Monetary | Tùy chỉnh Xboss | True | False | 0.0 | compute `_compute_min_contribution_base` (lưu) | - | xb_hr_payroll_administrative_region:17 | - |
| Max. Contribution by Employee | `max_contribution_employee` | Monetary | Tùy chỉnh Xboss | - | - | 0.0 | - | - | xb_hr_payroll_administrative_region:22 | - |
| Max. Contribution by Company | `max_contribution_company` | Monetary | Tùy chỉnh Xboss | - | - | 0.0 | - | - | xb_hr_payroll_administrative_region:24 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | payroll_contribution_type_id.company_id | - |
| `country_id` | related | administrative_region_id.country_id | - |
| `currency_id` | related | company_id.currency_id | - |
| `max_contribution_base` | field_default | - | xb_hr_payroll_administrative_region |
| `max_contribution_company` | field_default | - | xb_hr_payroll_administrative_region |
| `max_contribution_employee` | field_default | - | xb_hr_payroll_administrative_region |
| `min_contribution_base` | field_default | - | xb_hr_payroll_administrative_region |
| `min_contribution_base` | compute | ['administrative_region_id.minimum_wage'] | xb_hr_payroll_administrative_region |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `min_contribution_base` | `_compute_min_contribution_base` | Có | administrative_region_id.minimum_wage | xb_hr_payroll_administrative_region/models/admin_region_payroll_contrib.py:49 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `check_unique` | UNIQUE(administrative_region_id,payroll_contribution_type_id) | Administrative Region Payroll Contribution must be unique per Administrative Region & Payroll Contribution Type. | xb_hr_payroll_administrative_region/models/admin_region_payroll_contrib.py:4 |
| SQL `check_contrib_base` | CHECK(max_contribution_base >= min_contribution_base) | Max. Contribution Base must be greater than or equal Min. Contribution Base! | xb_hr_payroll_administrative_region/models/admin_region_payroll_contrib.py:4 |
| SQL `check_min_contrib_base_emp` | CHECK(min_contribution_base >= 0) | Min. Contribution Base must be greater than or equal 0! | xb_hr_payroll_administrative_region/models/admin_region_payroll_contrib.py:4 |
| SQL `check_max_contrib_emp` | CHECK(max_contribution_employee >= 0) | Max. Contribution by Employee must be greater than or equal 0! | xb_hr_payroll_administrative_region/models/admin_region_payroll_contrib.py:4 |
| SQL `check_max_contrib_comp` | CHECK(max_contribution_company >= 0) | Max. Contribution by Company must be greater than or equal 0! | xb_hr_payroll_administrative_region/models/admin_region_payroll_contrib.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_min_contribution_base`
Decorator: `api.depends('administrative_region_id.minimum_wage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/admin_region_payroll_contrib.py:49 | Không | - | min_contribution_base | - | - | - | - | - |

### `_qualify_contribution_base`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/admin_region_payroll_contrib.py:53 | Không | - | - | - | - | - | - | - |

### `name_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/admin_region_payroll_contrib.py:45 | Không | - | - | - | - | - | - | **ghi đè không super** |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| admin_region_payroll_contrib_action | Administrative Region Payroll Contribution | tree,form,search | - | - | xb_hr_payroll_administrative_region |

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
| admin_region_payroll_contrib_comp_rule | Administrative Region Payroll Contribution | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_payroll_administrative_region |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_hr_payroll_administrative_region |
| `xb_hr_payroll.group_hr_payroll_manager` | RWCD | xb_hr_payroll_administrative_region |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_payroll.group_hr_payroll_manager` | Administrator | xb_hr_payroll.group_hr_payroll_user, hr_contract.group_hr_contract_manager |
| `xb_hr_payroll_administrative_region.xb_hr_payroll.group_hr_payroll_manager` | - | xb_administrative_region.group_administrative_region_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_hr_payroll_administrative_region/models/admin_region_payroll_contrib.py:45 name_get | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| field_not_on_view | Thấp | xb_hr_payroll_administrative_region/models/admin_region_payroll_contrib.py:12 | Trường country_id không có trên view nào đã quét |
