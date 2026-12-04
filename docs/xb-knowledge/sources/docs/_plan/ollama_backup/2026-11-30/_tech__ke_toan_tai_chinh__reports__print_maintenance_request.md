# Hồ sơ kỹ thuật: Print Maintenance Request

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `d98d78655cb276b18da8759c521b4386`). Không chép code.

- report_id: `asset_mro_maintenance_management:asset_mro_maintenance_equipment_report`; loại: In chứng từ; model/xmlid: `asset_mro_maintenance_management.asset_mro_maintenance_equipment_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/print_maintenance_request.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `asset_mro_maintenance_management` | có | có | pms-scm-frm/asset_mro_maintenance_management/report/maintenance_request_report.xml record asset_mro_maintenance_management.asset_mro_maintenance_equipment_report |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/asset_mro_maintenance_management/report/maintenance_request_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: asset_mro_maintenance_management:asset_mro_maintenance_equipment_report

- Model: `maintenance.request`; report_type: `qweb-pdf`; report_name: `asset_mro_maintenance_management.print_maintenance_request`; output_file: `-`
- print_report_name: `-`
- Lớp action: asset_mro_maintenance_management (pms-scm-frm/asset_mro_maintenance_management/report/maintenance_request_report.xml)

## QWeb
- Template: `asset_mro_maintenance_management.print_maintenance_request`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: asset_mro_maintenance_management.print_maintenance_request (pms-scm-frm/asset_mro_maintenance_management/report/maintenance_request_report.xml)

Bảng trong `asset_mro_maintenance_management.print_maintenance_request`: th = []
  - tr foreach=None: [['Requested By'], ['t-field=doc.owner_user_id.name'], ['Team'], ['t-field=doc.maintenance_team_id.name'], [''], ['']]
  - tr foreach=None: [['Equipment'], ['t-field=doc.equipment_id.name'], ['Responsible'], ['t-field=doc.user_id.name'], ['']]
  - tr foreach=None: [['Request Date'], ['t-field=doc.request_date'], ['Scheduled Date'], ['t-field=doc.schedule_date'], ['']]

Bảng trong `asset_mro_maintenance_management.print_maintenance_request`: th = []
  - tr foreach=None: [['Product'], ['Description'], ['Quantity'], ['UOM']]
  - tr foreach=doc.material_ids: [['t-field=line.product_id.name'], ['t-field=line.description'], ['t-field=line.quantity'], ['t-field=line.uom_id.name']]

Bảng trong `asset_mro_maintenance_management.print_maintenance_request`: th = []
  - tr foreach=None: [['Checklist Name'], ['IS Validated ?'], ['Description']]
  - tr foreach=doc.checklist_ids: [['t-field=line.name'], ['t-field=line.is_ok'], ['t-field=line.note']]

Vòng lặp: `doc in docs`; `line in doc.material_ids`; `line in doc.checklist_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.owner_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.maintenance_team_id.name'}`
- `{'tag': 'span', 't-field': 'doc.equipment_id.name'}`
- `{'tag': 'span', 't-field': 'doc.user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.request_date'}`
- `{'tag': 'span', 't-field': 'doc.schedule_date'}`
- `{'tag': 'span', 't-field': 'line.product_id.name'}`
- `{'tag': 'span', 't-field': 'line.description'}`
- `{'tag': 'span', 't-field': 'line.quantity'}`
- `{'tag': 'span', 't-field': 'line.uom_id.name'}`
- `{'tag': 'span', 't-field': 'line.name'}`
- `{'tag': 'span', 't-field': 'line.is_ok'}`
- `{'tag': 'span', 't-field': 'line.note'}`

## Kiểm tra trường
- Biến: {'line in doc.material_ids': 'maintenance.request.material', 'line in doc.checklist_ids': 'maintenance.equipment.checklist'}
- Số chuỗi đã dò: 14
- Không thấy trường thiếu.
