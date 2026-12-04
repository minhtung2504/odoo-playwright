# Hồ sơ kỹ thuật: Business Trip Request

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `4b1343651556464f83eec5b82ba1fa12`). Không chép code.

- report_id: `cc1_project_audit:action_print_business_trip_request`; loại: In chứng từ; model/xmlid: `cc1_project_audit.action_print_business_trip_request`
- Tài liệu người dùng: `du_an_thi_cong/reports/business_trip_request.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_project_audit` | có | có | cc1/cc1_project_audit/data/ir_attachment_data.xml record cc1_project_audit.action_print_business_trip_request |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_project_audit/data/ir_attachment_data.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_project_audit:action_print_business_trip_request

- Model: `project.audit.plan`; report_type: `controller`; report_name: `business_trip_request_template`; output_file: `pdf`
- print_report_name: `'Business Trip Request'`
- Lớp action: cc1_project_audit (cc1/cc1_project_audit/data/ir_attachment_data.xml)
- File mẫu: `cc1/cc1_project_audit/templates/business_trip_request.odt`

## Bảng cột theo vòng lặp

Vòng lặp `index, auditor in enumerate(data['_object_'].auditor_ids)` (sheet Table2, hàng thân 3)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `index + 1` |
| 2 | Họ tên | `auditor.name or ''` |
| 3 | Chức danh | `auditor.employee_id.job_id.name or ''` |
| 4 | Phòng/Ban | `auditor.employee_id.department_id.name or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Table2/3/1 | `index + 1` |
| Table2/3/2 | `auditor.name or ''` |
| Table2/3/3 | `auditor.employee_id.job_id.name or ''` |
| Table2/3/4 | `auditor.employee_id.department_id.name or ''` |
| Table2/5/1 | `data['_object_'].note or ''` |
| Table2/7/1 | `data['_object_'].create_date.year if data['_object_'].create_date else ''` |
| Table2/7/3 | `data['_object_'].create_date.year if data['_object_'].create_date else ''` |
| Table2/7/4 | `data['_object_'].create_date.year if data['_object_'].create_date else ''` |
| p/2/0 | `data['_object_'].create_uid.name or '' ; data['_object_'].create_uid.employee_id.department_id.name or ''` |
| p/3/0 | `(data['_object_'].project_id.name or '')` |
| p/4/0 | `(data['_object_'].start_date.strftime('%d/%m/%Y') if data['_object_'].start_date else '')` |
| p/5/0 | `(data['_object_'].end_date.strftime('%d/%m/%Y') if data['_object_'].end_date else '')` |

## Nhãn tĩnh

PHIẾU ĐỀ XUẤT ĐI CÔNG TÁC, Mã hiệu: QĐ-HC-02-BMNgày ban hành: _________Số trang:, STT, Họ tên, Chức danh, Phòng/Ban, Ghi chú, Duyệt bởi(Ban TGĐ/GĐ Khối), Xem xét bởi(Trưởng phòng/Ban), Người đề xuất, Phương tiện đi lại đề xuất:,  Tự túc  Tàu hỏa  Máy bay:  Vietnam Airline  Jetstar  Bamboo,  Khác: xe TCT, Nơi lưu trú đề xuất:,  Tự túc  Khách sạn  Cơ sở của Tổng công ty/Công trình, Danh sách người lao động đi công tác:

## Điều kiện (if)

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 10
- Không thấy trường thiếu.
