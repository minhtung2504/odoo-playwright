# Hồ sơ kỹ thuật: `fleet.vehicle`

Mô tả: Vehicle  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `avatar.mixin`  
Thuộc tính: _description=Vehicle, _order=license_plate asc, acquisition_date asc, _rec_names_search=['name', 'driver_id.name']

## Số liệu

- Trường: 70 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 30 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 11 (Xboss 2); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| fleet | Chuẩn Odoo | define | models/fleet_vehicle.py:20 |
| hr_fleet | Chuẩn Odoo | extend | models/fleet_vehicle.py:6 |
| vehicle_booking | Tùy chỉnh Xboss | extend | models/fleet_vehicle.py:7 |
| cc1_vehicle_booking_approval | Tùy chỉnh Xboss | extend | models/fleet_vehicle.py:15 |
| hotfix_cc1_vehicle_booking_approval_01 | Tùy chỉnh Xboss | extend | models/fleet_vehicle.py:11 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_vehicle_name` (lưu) | - | fleet:31 | - |
| Vehicle Description | `description` | Html | Chuẩn Odoo | - | - | - | - | - | fleet:32 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | fleet:33 | - |
| Fleet Manager | `manager_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.users | fleet:34 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | fleet:38 | - |
| - | `currency_id` | Many2one | Chuẩn Odoo | - | - | - | related `company_id.currency_id` | res.currency | fleet:42 | - |
| - | `country_id` | Many2one | Chuẩn Odoo | - | - | - | related `company_id.country_id` | res.country | fleet:43 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | - | - | related `country_id.code` | - | fleet:44 | - |
| - | `license_plate` | Char | Chuẩn Odoo | - | - | - | - | - | fleet:45 | - |
| Chassis Number | `vin_sn` | Char | Chuẩn Odoo | - | - | - | - | - | fleet:47 | - |
| Trailer Hitch | `trailer_hook` | Boolean | Chuẩn Odoo | - | False | False | compute `_compute_model_fields` (lưu) | - | fleet:48 | - |
| Driver | `driver_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | fleet:49 | - |
| Future Driver | `future_driver_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | fleet:50 | - |
| Model | `model_id` | Many2one | Chuẩn Odoo | True | - | - | - | fleet.vehicle.model | fleet:51 | - |
| Brand | `brand_id` | Many2one | Chuẩn Odoo | - | False | - | related `model_id.brand_id` | fleet.vehicle.model.brand | fleet:54 | - |
| Assignment Logs | `log_drivers` | One2many | Chuẩn Odoo | - | - | - | - | fleet.vehicle.assignation.log | fleet:55 | - |
| Services Logs | `log_services` | One2many | Chuẩn Odoo | - | - | - | - | fleet.vehicle.log.services | fleet:56 | - |
| Contracts | `log_contracts` | One2many | Chuẩn Odoo | - | - | - | - | fleet.vehicle.log.contract | fleet:57 | - |
| Contract Count | `contract_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_count_all` | - | fleet:58 | - |
| Services | `service_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_count_all` | - | fleet:59 | - |
| Odometer | `odometer_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_count_all` | - | fleet:60 | - |
| Drivers History Count | `history_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_count_all` | - | fleet:61 | - |
| Assignment Date | `next_assignation_date` | Date | Chuẩn Odoo | - | - | - | - | - | fleet:62 | - |
| Order Date | `order_date` | Date | Chuẩn Odoo | - | - | - | - | - | fleet:63 | - |
| Registration Date | `acquisition_date` | Date | Chuẩn Odoo | False | - | fields.Date.today | - | - | fleet:64 | - |
| First Contract Date | `first_contract_date` | Date | Chuẩn Odoo | - | - | fields.Date.today | - | - | fleet:67 | - |
| - | `color` | Char | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:68 | - |
| State | `state_id` | Many2one | Chuẩn Odoo | - | - | _get_default_state | - | fleet.vehicle.state | fleet:69 | - |
| - | `location` | Char | Chuẩn Odoo | - | - | - | - | - | fleet:73 | - |
| Seats Number | `seats` | Integer | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:74 | - |
| Model Year | `model_year` | Char | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:75 | - |
| Doors Number | `doors` | Integer | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:76 | - |
| Tags | `tag_ids` | Many2many | Chuẩn Odoo | - | - | - | - | fleet.vehicle.tag | fleet:77 | - |
| Last Odometer | `odometer` | Float | Chuẩn Odoo | - | - | - | compute `_get_odometer` | - | fleet:78 | - |
| Odometer Unit | `odometer_unit` | Selection | Chuẩn Odoo | True | - | kilometers | - | `kilometers` = km; `miles` = mi | fleet:80 | - |
| Transmission | `transmission` | Selection | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | `manual` = Manual; `automatic` = Automatic | fleet:84 | - |
| Fuel Type | `fuel_type` | Selection | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | `FUEL_TYPES` | fleet:87 | - |
| - | `horsepower` | Integer | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:88 | - |
| Horsepower Taxation | `horsepower_tax` | Float | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:89 | - |
| Power | `power` | Integer | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:90 | - |
| CO2 Emissions | `co2` | Float | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:91 | - |
| CO2 Standard | `co2_standard` | Char | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:92 | - |
| Category | `category_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | fleet.vehicle.model.category | fleet:93 | - |
| - | `image_128` | Image | Chuẩn Odoo | - | True | - | related `model_id.image_128` | - | fleet:94 | - |
| Has Contracts to renew | `contract_renewal_due_soon` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_contract_reminder` | - | fleet:95 | - |
| Has Contracts Overdue | `contract_renewal_overdue` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_contract_reminder` | - | fleet:97 | - |
| Name of contract to renew soon | `contract_renewal_name` | Text | Chuẩn Odoo | - | - | - | compute `_compute_contract_reminder` | - | fleet:99 | - |
| Total of contracts due or overdue minus one | `contract_renewal_total` | Text | Chuẩn Odoo | - | - | - | compute `_compute_contract_reminder` | - | fleet:100 | - |
| Last Contract State | `contract_state` | Selection | Chuẩn Odoo | False | - | - | compute `_compute_contract_reminder` | `futur` = Incoming; `open` = In Progress; `expired` = Expired; `closed` = Closed | fleet:101 | - |
| Catalog Value (VAT Incl.) | `car_value` | Float | Chuẩn Odoo | - | - | - | - | - | fleet:107 | - |
| Purchase Value | `net_car_value` | Float | Chuẩn Odoo | - | - | - | - | - | fleet:108 | - |
| - | `residual_value` | Float | Chuẩn Odoo | - | - | - | - | - | fleet:109 | - |
| - | `plan_to_change_car` | Boolean | Chuẩn Odoo | - | False | - | related `driver_id.plan_to_change_car` | - | fleet:110 | - |
| - | `plan_to_change_bike` | Boolean | Chuẩn Odoo | - | False | - | related `driver_id.plan_to_change_bike` | - | fleet:111 | - |
| - | `vehicle_type` | Selection | Chuẩn Odoo | - | - | - | related `model_id.vehicle_type` | - | fleet:112 | - |
| Bike Frame Type | `frame_type` | Selection | Chuẩn Odoo | - | - | - | - | `diamant` = Diamant; `trapez` = Trapez; `wave` = Wave | fleet:113 | - |
| - | `electric_assistance` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_model_fields` (lưu) | - | fleet:114 | - |
| - | `frame_size` | Float | Chuẩn Odoo | - | - | - | - | - | fleet:115 | - |
| - | `service_activity` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_service_activity` | `none` = None; `overdue` = Overdue; `today` = Today | fleet:116 | - |
| Properties | `vehicle_properties` | Properties | Chuẩn Odoo | - | - | - | - | - | fleet:121 | - |
| - | `mobility_card` | Char | Chuẩn Odoo | - | - | - | compute `_compute_mobility_card` (lưu) | - | hr_fleet:9 | - |
| Driver (Employee) | `driver_employee_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_driver_employee_id` (lưu) | hr.employee | hr_fleet:10 | - |
| - | `driver_employee_name` | Char | Chuẩn Odoo | - | - | - | related `driver_employee_id.name` | - | hr_fleet:16 | - |
| Future Driver (Employee) | `future_driver_employee_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_future_driver_employee_id` (lưu) | hr.employee | hr_fleet:17 | - |
| Bookings | `vehicle_booking_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | vehicle.booking | vehicle_booking:10 | - |
| Bookings Count | `bookings_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_bookings_count` | - | vehicle_booking:11 | - |
| - | `driver_fuel_card` | Char | Tùy chỉnh Xboss | - | False | - | related `driver_id.fuel_card` | - | vehicle_booking:13 | - |
| Allow Booking | `allow_booking` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_vehicle_booking_approval:18 | hotfix_cc1_vehicle_booking_approval_01 |
| Is the Vehicle Available | `is_available` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_available` | - | cc1_vehicle_booking_approval:20 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `acquisition_date` | field_default | fields.Date.today | fleet |
| `active` | field_default | True | fleet |
| `allow_booking` | field_default | - | hotfix_cc1_vehicle_booking_approval_01 |
| `bookings_count` | compute | - | vehicle_booking |
| `brand_id` | related | model_id.brand_id | - |
| `category_id` | compute | ['model_id'] | fleet |
| `co2` | compute | ['model_id'] | fleet |
| `co2_standard` | compute | ['model_id'] | fleet |
| `color` | compute | ['model_id'] | fleet |
| `company_id` | field_default | lambda self: self.env.company | fleet |
| `contract_count` | compute | - | fleet |
| `contract_renewal_due_soon` | compute | ['log_contracts'] | fleet |
| `contract_renewal_name` | compute | ['log_contracts'] | fleet |
| `contract_renewal_overdue` | compute | ['log_contracts'] | fleet |
| `contract_renewal_total` | compute | ['log_contracts'] | fleet |
| `contract_state` | compute | ['log_contracts'] | fleet |
| `country_code` | related | country_id.code | - |
| `country_id` | related | company_id.country_id | - |
| `currency_id` | related | company_id.currency_id | - |
| `doors` | compute | ['model_id'] | fleet |
| `driver_employee_id` | compute | ['driver_id'] | hr_fleet |
| `driver_employee_name` | related | driver_employee_id.name | - |
| `driver_fuel_card` | related | driver_id.fuel_card | - |
| `electric_assistance` | compute | ['model_id'] | fleet |
| `first_contract_date` | field_default | fields.Date.today | fleet |
| `fuel_type` | compute | ['model_id'] | fleet |
| `future_driver_employee_id` | compute | ['future_driver_id'] | hr_fleet |
| `history_count` | compute | - | fleet |
| `horsepower` | compute | ['model_id'] | fleet |
| `horsepower_tax` | compute | ['model_id'] | fleet |
| `image_128` | related | model_id.image_128 | - |
| `is_available` | compute | ['vehicle_booking_ids'] | cc1_vehicle_booking_approval |
| `mobility_card` | compute | ['driver_id'] | hr_fleet |
| `model_year` | compute | ['model_id'] | fleet |
| `name` | compute | ['model_id.brand_id.name', 'model_id.name', 'license_plate', 'license_plate', 'driver_id.name'] | cc1_vehicle_booking_approval |
| `odometer` | compute | - | fleet |
| `odometer_count` | compute | - | fleet |
| `odometer_unit` | field_default | kilometers | fleet |
| `plan_to_change_bike` | related | driver_id.plan_to_change_bike | - |
| `plan_to_change_bike` | create_override | - | fleet |
| `plan_to_change_car` | related | driver_id.plan_to_change_car | - |
| `plan_to_change_car` | create_override | - | fleet |
| `power` | compute | ['model_id'] | fleet |
| `seats` | compute | ['model_id'] | fleet |
| `service_activity` | compute | ['log_services'] | fleet |
| `service_count` | compute | - | fleet |
| `state_id` | field_default | _get_default_state | fleet |
| `trailer_hook` | field_default | - | fleet |
| `trailer_hook` | compute | ['model_id'] | fleet |
| `transmission` | compute | ['model_id'] | fleet |
| `vehicle_type` | related | model_id.vehicle_type | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_vehicle_name` | Có | model_id.brand_id.name, model_id.name, license_plate, license_plate, driver_id.name | cc1_vehicle_booking_approval/models/fleet_vehicle.py:35 |
| `trailer_hook` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `contract_count` | `_compute_count_all` | Không | - | fleet/models/fleet_vehicle.py:166 |
| `service_count` | `_compute_count_all` | Không | - | fleet/models/fleet_vehicle.py:166 |
| `odometer_count` | `_compute_count_all` | Không | - | fleet/models/fleet_vehicle.py:166 |
| `history_count` | `_compute_count_all` | Không | - | fleet/models/fleet_vehicle.py:166 |
| `color` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `seats` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `model_year` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `doors` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `odometer` | `_get_odometer` | Không | - | fleet/models/fleet_vehicle.py:150 |
| `transmission` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `fuel_type` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `horsepower` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `horsepower_tax` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `power` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `co2` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `co2_standard` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `category_id` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `contract_renewal_due_soon` | `_compute_contract_reminder` | Không | log_contracts | fleet/models/fleet_vehicle.py:197 |
| `contract_renewal_overdue` | `_compute_contract_reminder` | Không | log_contracts | fleet/models/fleet_vehicle.py:197 |
| `contract_renewal_name` | `_compute_contract_reminder` | Không | log_contracts | fleet/models/fleet_vehicle.py:197 |
| `contract_renewal_total` | `_compute_contract_reminder` | Không | log_contracts | fleet/models/fleet_vehicle.py:197 |
| `contract_state` | `_compute_contract_reminder` | Không | log_contracts | fleet/models/fleet_vehicle.py:197 |
| `electric_assistance` | `_compute_model_fields` | Có | model_id | fleet/models/fleet_vehicle.py:130 |
| `service_activity` | `_compute_service_activity` | Không | log_services | fleet/models/fleet_vehicle.py:124 |
| `mobility_card` | `_compute_mobility_card` | Có | driver_id | hr_fleet/models/fleet_vehicle.py:53 |
| `driver_employee_id` | `_compute_driver_employee_id` | Có | driver_id | hr_fleet/models/fleet_vehicle.py:25 |
| `future_driver_employee_id` | `_compute_future_driver_employee_id` | Có | future_driver_id | hr_fleet/models/fleet_vehicle.py:39 |
| `bookings_count` | `_compute_bookings_count` | Không | - | vehicle_booking/models/fleet_vehicle.py:19 |
| `is_available` | `_compute_is_available` | Không | vehicle_booking_ids | cc1_vehicle_booking_approval/models/fleet_vehicle.py:24 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Apply New Driver | `action_accept_driver_change` | object | not future_driver_id | - | - | fleet |
| - | `open_assignation_logs` | object | - | - | - | fleet |
| - | `return_action_to_open` | object | - | - | - | fleet |
| - | `return_action_to_open` | object | service_activity != 'none' | - | - | fleet |
| - | `return_action_to_open` | object | service_activity != 'overdue' | - | - | fleet |
| - | `return_action_to_open` | object | service_activity != 'today' | - | - | fleet |
| - | `return_action_to_open` | object | vehicle_type != 'car' | - | - | fleet |
| - | `open_assignation_logs` | - | - | - | - | hr_fleet |
| - | `action_open_employee` | object | not driver_employee_id | hr.group_hr_user | - | hr_fleet |
| - | `return_action_to_open` | - | - | - | - | vehicle_booking |
| - | `action_view_bookings` | object | - | - | - | vehicle_booking |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_vehicle_name`
Decorator: `api.depends('license_plate', 'driver_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:146 | Không | - | name | - | - | - | - | - |
| 2 | cc1_vehicle_booking_approval | Tùy chỉnh Xboss | models/fleet_vehicle.py:35 | Không | - | name | - | - | - | - | ghi đè chuẩn |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:289 | Có | 1/2 | plan_to_change_bike, plan_to_change_car | tạo ? | - | 3 | - | ref fleet.fleet_vehicle_state_waiting_list; gọi _clean_vals_internal_user |
| 2 | hr_fleet | Chuẩn Odoo | models/fleet_vehicle.py:101 | Có | 1/0 | - | tạo ? | - | - | - | gọi _update_create_write_vals |

### `open_assignation_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:405 | Không | - | - | - | - | - | - | mở fleet.vehicle.assignation.log |
| 2 | hr_fleet | Chuẩn Odoo | models/fleet_vehicle.py:128 | Có | 0/2 | - | - | - | - | - | ref hr_fleet.fleet_vehicle_assignation_log_view_list |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:308 | Có | 5/1 | plan_to_change_bike, plan_to_change_car | - | - | 3 | - | ref fleet.fleet_vehicle_state_waiting_list; activity_schedule; gọi _clean_vals_internal_user |
| 2 | hr_fleet | Chuẩn Odoo | models/fleet_vehicle.py:106 | Có | 2/0 | - | - | - | - | - | gọi _update_create_write_vals |

### `_clean_vals_internal_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:275 | Không | - | - | - | - | - | - | - |

### `_compute_bookings_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | vehicle_booking | Tùy chỉnh Xboss | models/fleet_vehicle.py:19 | Không | - | bookings_count | - | - | - | - | - |

### `_compute_contract_reminder`
Decorator: `api.depends('log_contracts')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:197 | Không | - | contract_renewal_due_soon, contract_renewal_name, contract_renewal_overdue, contract_renewal_total, contract_state | - | - | 1 | - | - |

### `_compute_count_all`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:166 | Không | - | contract_count, history_count, odometer_count, service_count | - | - | - | - | - |

### `_compute_driver_employee_id`
Decorator: `api.depends('driver_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_fleet | Chuẩn Odoo | models/fleet_vehicle.py:25 | Không | - | driver_employee_id | - | - | - | - | - |

### `_compute_future_driver_employee_id`
Decorator: `api.depends('future_driver_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_fleet | Chuẩn Odoo | models/fleet_vehicle.py:39 | Không | - | future_driver_employee_id | - | - | - | - | - |

### `_compute_is_available`
Decorator: `api.depends('vehicle_booking_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_vehicle_booking_approval | Tùy chỉnh Xboss | models/fleet_vehicle.py:24 | Không | - | is_available | - | - | - | - | - |

### `_compute_mobility_card`
Decorator: `api.depends('driver_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_fleet | Chuẩn Odoo | models/fleet_vehicle.py:53 | Không | - | mobility_card | - | - | - | - | - |

### `_compute_model_fields`
Decorator: `api.depends('model_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:130 | Không | - | - | - | - | - | - | - |

### `_compute_service_activity`
Decorator: `api.depends('log_services')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:124 | Không | - | service_activity | - | - | - | - | - |

### `_get_analytic_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:235 | Không | - | - | - | - | - | - | - |

### `_get_default_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:27 | Không | - | - | - | - | - | - | ref fleet.fleet_vehicle_state_new_request |

### `_get_driver_history_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:339 | Không | - | - | - | - | - | - | - |

### `_get_odometer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:150 | Không | - | odometer | - | - | - | - | - |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:368 | Không | - | - | - | - | - | - | - |

### `_search_contract_renewal_due_soon`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:239 | Không | - | - | - | - | 1 | - | - |

### `_search_get_overdue_contract_reminder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:259 | Không | - | - | - | - | - | - | - |

### `_set_odometer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:159 | Không | - | - | tạo fleet.vehicle.odometer | - | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:399 | Có | 2/0 | - | - | - | - | - | ref fleet.mt_fleet_driver_updated |

### `_update_create_write_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_fleet | Chuẩn Odoo | models/fleet_vehicle.py:62 | Không | - | driver_employee_id, driver_id, future_driver_employee_id, future_driver_id | - | - | 4 | - | - |

### `act_show_log_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:385 | Không | - | - | - | - | - | - | - |

### `action_accept_driver_change`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:353 | Không | - | driver_id, future_driver_id, plan_to_change_bike, plan_to_change_car | - | - | 2 | - | - |

### `action_open_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_fleet | Chuẩn Odoo | models/fleet_vehicle.py:118 | Không | - | - | - | - | - | - | mở hr.employee |

### `action_view_bookings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | vehicle_booking | Tùy chỉnh Xboss | models/fleet_vehicle.py:28 | Không | - | - | - | - | - | - | mở vehicle.booking |

### `create_driver_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:347 | Không | - | - | tạo fleet.vehicle.assignation.log | - | - | - | - |

### `return_action_to_open`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fleet | Chuẩn Odoo | models/fleet_vehicle.py:371 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| fleet_vehicle_action | Vehicles | kanban,tree,form,pivot,activity | - | - | fleet |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| fleet_vehicle_menu | Fleet | fleet_vehicles | fleet_group_user | fleet |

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
| fleet_rule_vehicle_visibility_user | User can only see his/her vehicle | [('driver_id','=',user.partner_id.id)] | ['fleet_group_user'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'False'} | fleet |
| fleet_rule_vehicle_visibility_manager | Administrator has all rights on vehicle | - | ['fleet_group_manager'] | - | fleet |
| ir_rule_fleet_vehicle | Fleet vehicle: Multi Company | [('company_id', 'in', company_ids + [False])] | - | - | fleet |
| hr_fleet_rule_vehicle_visibility_hr_officier | Hr Officer read rights on vehicle with employees assigned | ['\|', ('driver_employee_id', '!=', False), ('future_driver_employee_id', '!=', False)] | ['hr.group_hr_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_fleet |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `fleet.fleet_group_user` | Officer: Manage all vehicles | base.group_user |
| `fleet.fleet_group_manager` | Administrator | fleet_group_user |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | vehicle_booking/models/fleet_vehicle.py:10 | Trường vehicle_booking_ids không có trên view nào đã quét |
| overrides_core | Thông tin | cc1_vehicle_booking_approval/models/fleet_vehicle.py:35 _compute_vehicle_name | Ghi đè hàm chuẩn Odoo |
