# Hồ sơ kỹ thuật: Báo cáo danh sách tài liệu đính kèm

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `1bc1f0cd284e37048ecfe6cf45eb3e09`). Không chép code.

- report_id: `xb_attachment_zip_download:action_request_print_attachment`; loại: In chứng từ; model/xmlid: `xb_attachment_zip_download.action_request_print_attachment`
- Tài liệu người dùng: `he_thong_cntt/reports/bao_cao_danh_sach_tai_lieu_dinh_kem.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_attachment_zip_download` | có | có | pms-scm-frm/xb_attachment_zip_download/wizard/wizard_request_download_zip_file_views.xml record xb_attachment_zip_download.action_request_print_attachment |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/xb_attachment_zip_download/wizard/wizard_request_download_zip_file_views.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_attachment_zip_download:action_request_print_attachment

- Model: `wizard.request.download.zip.file`; report_type: `controller`; report_name: `List Attachment Files Reports`; output_file: `xlsx`
- print_report_name: `(object._get_report_base_filename())`
- Lớp action: xb_attachment_zip_download (pms-scm-frm/xb_attachment_zip_download/wizard/wizard_request_download_zip_file_views.xml)
- File mẫu: `pms-scm-frm/xb_attachment_zip_download/templates/statistical_attachment.ods`

## Bảng cột theo vòng lặp

Vòng lặp `count,line in enumerate(data.attachment_ids,1)` (sheet Sheet1, hàng thân 6)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `count` |
| 2 | ? | `line.filename or ''` |
| 3 | ? | `line.dataformat or ''` |
| 4 | ? | `line.create_uname or ''` |
| 5 | ? | `line.create_date or ''` |
| 6 | ? | `line.type or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/2/1 | `data.column.title or ''` |
| Sheet1/4/1 | `data.column.col_seq or ''` |
| Sheet1/4/2 | `data.column.col_filename or ''` |
| Sheet1/4/3 | `data.column.col_dataformat or ''` |
| Sheet1/4/4 | `data.column.col_create_uid or ''` |
| Sheet1/4/5 | `data.column.col_create_date or ''` |
| Sheet1/4/6 | `data.column.col_type or ''` |
| Sheet1/6/1 | `count` |
| Sheet1/6/2 | `line.filename or ''` |
| Sheet1/6/3 | `line.dataformat or ''` |
| Sheet1/6/4 | `line.create_uname or ''` |
| Sheet1/6/5 | `line.create_date or ''` |
| Sheet1/6/6 | `line.type or ''` |

## Nhãn tĩnh



## Điều kiện (if)

## custom_report()
- xb_attachment_zip_download `pms-scm-frm/xb_attachment_zip_download/wizard/wizard_request_download_zip_file.py:84` (wizard.request.download.zip.file) nhánh=không; khớp báo cáo này=False; khóa=['attachment_ids', 'column']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
