# Hồ sơ kỹ thuật: DS hợp đồng hiện hành

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `0ea42a5b260a6a7cfca58f72801ee314`). Không chép code.

- report_id: `cc1_hcm:action_print_ds_hd_hien_hanh`; loại: In chứng từ; model/xmlid: `cc1_hcm.action_print_ds_hd_hien_hanh`
- Tài liệu người dùng: `nhan_su_luong/reports/ds_hop_dong_hien_hanh.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm` | có | có | cc1/cc1_hcm/data/ir_actions_data.xml record cc1_hcm.action_print_ds_hd_hien_hanh |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm/data/ir_actions_data.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm:action_print_ds_hd_hien_hanh

- Model: `hr.contract`; report_type: `controller`; report_name: `hd_hien_hanh`; output_file: `xlsx`
- print_report_name: `'DS hợp đồng hiện hành'`
- Lớp action: cc1_hcm (cc1/cc1_hcm/data/ir_actions_data.xml)
- File mẫu: `cc1/cc1_hcm/templates/template_ds_hd_hien_hanh.ods`

## Bảng cột theo vòng lặp

Vòng lặp `idx, doc in enumerate(data['_object_'])` (sheet Sheet1, hàng thân 4)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `idx+1` |
| 2 | THÔNG TIN NHÂN SỰ / MSNV | `doc.employee_id.code` |
| 3 | THÔNG TIN NHÂN SỰ / Họ tên | `doc.employee_id.name` |
| 5 | THÔNG TIN NHÂN SỰ / Phòng ban | `doc.employee_id.department_id.name` |
| 6 | THÔNG TIN NHÂN SỰ / Chức danh | `doc.job_id.name` |
| 7 | THÔNG TIN NHÂN SỰ / Cấp bậc | `doc.job_level_id.name` |
| 8 | THÔNG TIN NHÂN SỰ / Ký hiệu cấp bậc | `doc.job_level_id.code` |
| 9 | THÔNG TIN NHÂN SỰ / Ngày vào công ty | `doc.employee_id.first_contract_date` |
| 10 | THÙ LAO TRÊN HỢP ĐỒNG / Lương cơ bản chính thức/ hiện tại | `doc.wage` |
| 11 | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp nhà ở chính thức/ hiện tại | `doc.advantage_ids.filtered(lambda x: x.code == 'HTNO').amount` |
| 12 | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công trường chính thức/ hiện tại | `doc.advantage_ids.filtered(lambda x: x.code == 'PCCT').amount` |
| 13 | THÙ LAO TRÊN HỢP ĐỒNG / Trợ cấp công hồ sơ năng lực chính thức/ hiện tại | `doc.advantage_ids.filtered(lambda x: x.code == 'HSNL').amount` |
| 14 | PHỤ CẤP TRÊN HĐ / PC trách nhiệm chính thức/ hiện tại | `doc.advantage_ids.filtered(lambda x: x.code == 'PCTN').amount` |
| 15 | PHỤ CẤP TRÊN HĐ / PC kiêm nhiệm chính thức/ hiện tại | `doc.advantage_ids.filtered(lambda x: x.code == 'PCKN').amount` |
| 16 | TRỢ CẤP / Cơm | `doc.advantage_ids.filtered(lambda x: x.code == 'HTC').amount` |
| 17 | TRỢ CẤP / Điện thoại | `doc.advantage_ids.filtered(lambda x: x.code == 'HTDT').amount` |
| 18 | TRỢ CẤP / Xăng xe đi lại | `doc.advantage_ids.filtered(lambda x: x.code == 'HTXX').amount` |
| 19 | TRỢ CẤP / TC khác | `doc.advantage_ids.filtered(lambda x: x.code == 'TCK').amount` |
| 20 | THÔNG TIN HỢP ĐỒNG / Kiểu hợp đồng | `doc.contract_type_id.name` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/4/1 | `idx+1` |
| Sheet1/4/2 | `doc.employee_id.code` |
| Sheet1/4/3 | `doc.employee_id.name` |
| Sheet1/4/5 | `doc.employee_id.department_id.name` |
| Sheet1/4/6 | `doc.job_id.name` |
| Sheet1/4/7 | `doc.job_level_id.name` |
| Sheet1/4/8 | `doc.job_level_id.code` |
| Sheet1/4/9 | `doc.employee_id.first_contract_date` |
| Sheet1/4/10 | `doc.wage` |
| Sheet1/4/11 | `doc.advantage_ids.filtered(lambda x: x.code == 'HTNO').amount` |
| Sheet1/4/12 | `doc.advantage_ids.filtered(lambda x: x.code == 'PCCT').amount` |
| Sheet1/4/13 | `doc.advantage_ids.filtered(lambda x: x.code == 'HSNL').amount` |
| Sheet1/4/14 | `doc.advantage_ids.filtered(lambda x: x.code == 'PCTN').amount` |
| Sheet1/4/15 | `doc.advantage_ids.filtered(lambda x: x.code == 'PCKN').amount` |
| Sheet1/4/16 | `doc.advantage_ids.filtered(lambda x: x.code == 'HTC').amount` |
| Sheet1/4/17 | `doc.advantage_ids.filtered(lambda x: x.code == 'HTDT').amount` |
| Sheet1/4/18 | `doc.advantage_ids.filtered(lambda x: x.code == 'HTXX').amount` |
| Sheet1/4/19 | `doc.advantage_ids.filtered(lambda x: x.code == 'TCK').amount` |
| Sheet1/4/20 | `doc.contract_type_id.name` |

## Nhãn tĩnh

THÔNG TIN NHÂN SỰ, THÙ LAO TRÊN HỢP ĐỒNG, PHỤ CẤP TRÊN HĐ, TRỢ CẤP, THÔNG TIN HỢP ĐỒNG, STT, MSNV, Họ tên, Khối, Phòng ban, Chức danh, Cấp bậc, Ký hiệu cấp bậc, Ngày vào công ty, Lương cơ bản chính thức/ hiện tại, Trợ cấp nhà ở chính thức/ hiện tại, Trợ cấp công trường chính thức/ hiện tại, Trợ cấp công hồ sơ năng lực chính thức/ hiện tại, PC trách nhiệm chính thức/ hiện tại, PC kiêm nhiệm chính thức/ hiện tại, Cơm, Điện thoại, Xăng xe đi lại, TC khác, Kiểu hợp đồng

## Điều kiện (if)

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 10
- Không thấy trường thiếu.
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'HTNO').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'PCCT').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'HSNL').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'PCTN').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'PCKN').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'HTC').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'HTDT').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'HTXX').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.advantage_ids.filtered(lambda x: x.code == 'TCK').amount`: đọc `amount` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- Phát hiện từ mẫu: Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (9 ô) (cc1/cc1_hcm/templates/template_ds_hd_hien_hanh.ods: filtered(...).amount)
