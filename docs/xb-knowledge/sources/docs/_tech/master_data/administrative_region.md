# Hồ sơ kỹ thuật: `administrative.region`

Mô tả: Administrative Region  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Administrative Region

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_administrative_region | Tùy chỉnh Xboss | define | models/administrative_region.py:4 |
| xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | extend | models/administrative_region.py:4 |
| l10n_vn_xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | extend | models/administrative_region.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_administrative_region:9 | - |
| Country | `country_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | res.country | xb_administrative_region:10 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `country_id.currency_id` | - | xb_administrative_region:11 | - |
| Minimum Wage | `minimum_wage` | Monetary | Tùy chỉnh Xboss | - | - | 0.0 | - | - | xb_hr_payroll_administrative_region:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `currency_id` | related | country_id.currency_id | - |
| `minimum_wage` | field_default | - | xb_hr_payroll_administrative_region |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_l10n_vn_set_minimum_wage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/administrative_region.py:7 | Không | - | - | - | - | - | - | ref xml_region |

### `name_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_administrative_region | Tùy chỉnh Xboss | models/administrative_region.py:13 | Không | - | - | - | - | - | - | **ghi đè không super** |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| administrative_region_action | Administrative Region | tree,form | - | - | xb_administrative_region |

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
| `(mọi người)` | R--- | xb_administrative_region |
| `base.group_partner_manager` | RWCD | xb_administrative_region |
| `xb_administrative_region.group_administrative_region_manager` | RWCD | xb_administrative_region |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_partner_manager` | Contact Creation | - |
| `xb_administrative_region.group_administrative_region_manager` | Administrative Region Creation | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_administrative_region/models/administrative_region.py:13 name_get | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll_administrative_region/models/administrative_region.py:7 _l10n_vn_set_minimum_wage | Tham chiếu cứng: xml_region |
