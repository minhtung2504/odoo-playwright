# Hồ sơ kỹ thuật: In kết quả cuộc thi

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `5dd5b8aad0187f7fadaf15c244e610eb`). Không chép code.

- report_id: `xb_hr_contest:contest_result_report`; loại: In chứng từ; model/xmlid: `xb_hr_contest.contest_result_report`
- Tài liệu người dùng: `nhan_su_luong/reports/in_ket_qua_cuoc_thi.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_contest` | có | có | xboss/core/xb_hr_contest/report/contest_reports.xml record xb_hr_contest.contest_result_report |

## 2. Điểm vào


## 6. File nguồn

- `xboss/core/xb_hr_contest/report/contest_reports.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_hr_contest:contest_result_report

- Model: `hr.contest`; report_type: `qweb-pdf`; report_name: `xb_hr_contest.contest_result`; output_file: `-`
- print_report_name: `-`
- Lớp action: xb_hr_contest (xboss/core/xb_hr_contest/report/contest_reports.xml)

## QWeb
- Template: `xb_hr_contest.contest_result`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: xb_hr_contest.contest_result (xboss/core/xb_hr_contest/report/contest_reports.xml)

Bảng trong `xb_hr_contest.contest_result`: th = []
  - tr foreach=None: [['Description'], ['t-field=doc.description']]
  - tr foreach=None: [['Contest Start'], ['t-field=doc.start_date'], ['Contest End'], ['t-field=doc.end_date']]

Bảng trong `xb_hr_contest.contest_result`: th = ['Participant', 'Entry', 'Rating']
  - tr foreach=doc.entry_ids: [['t-field=entry.code'], ['t-field=entry.name'], ['t-field=entry.vote_count']]

Vòng lặp: `doc in docs`; `entry in doc.entry_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.status'}`
- `{'tag': 'span', 't-field': 'doc.description'}`
- `{'tag': 'span', 't-field': 'doc.start_date'}`
- `{'tag': 'span', 't-field': 'doc.end_date'}`
- `{'tag': 'span', 't-field': 'entry.code'}`
- `{'tag': 'span', 't-field': 'entry.name'}`
- `{'tag': 'span', 't-field': 'entry.vote_count'}`

## Kiểm tra trường
- Biến: {'entry in doc.entry_ids': 'hr.contest.entry'}
- Số chuỗi đã dò: 8
- Không thấy trường thiếu.
