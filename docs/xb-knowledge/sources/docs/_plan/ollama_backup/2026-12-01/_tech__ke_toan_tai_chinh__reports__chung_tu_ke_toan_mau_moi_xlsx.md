# Hồ sơ kỹ thuật: Chứng từ kế toán_mẫu mới (XLSX)

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `566accd71f240552e65d3a9c26d10a14`). Không chép code.

- report_id: `cc1_frm:report_chung_tu_ke_toan_xlsx`; loại: In chứng từ; model/xmlid: `cc1_frm.report_chung_tu_ke_toan_xlsx`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/chung_tu_ke_toan_mau_moi_xlsx.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_frm` | có | có | pms-scm-frm/cc1_frm/reports/account_move_report.xml record cc1_frm.report_chung_tu_ke_toan_xlsx |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_frm/reports/account_move_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_frm:report_chung_tu_ke_toan_xlsx

- Model: `account.move`; report_type: `controller`; report_name: `cc1_frm.chung_tu_ke_toan_xlsx`; output_file: `xlsx`
- print_report_name: `'[%s] Chứng từ kế toán' % (object.name or 'N/A')`
- Lớp action: cc1_frm (pms-scm-frm/cc1_frm/reports/account_move_report.xml)
- File mẫu: `pms-scm-frm/cc1_frm/templates/chung_tu_ke_toan_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `index, line in enumerate(data['_object_'].line_ids)` (sheet Sheet1, hàng thân 11)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `str(index + 1)` |
| 2 | Diễn giải | `line.name or ''` |
| 3 | Tài khoản | `line.account_id.code or ''` |
| 4 | Phát sinh nợ | `data['_tools_'].formatLang(line.debit or 0,0) if line.debit else ''` |
| 5 | Phát sinh có | `data['_tools_'].formatLang(line.credit or 0, 0) if line.credit else ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/1/1 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/2/1 | `data['_object_'].company_id.partner_id.contact_address_inline or ''` |
| Sheet1/6/1 | `data['_object_'].partner_id.name or data['_object_'].line_ids.partner_id[:1].name or ''` |
| Sheet1/6/5 | `data['_object_'].name or ''` |
| Sheet1/7/1 | `data['_object_'].partner_id.contact_address_inline or data['_object_'].invoice_line_ids.partner_id[:1].contact_address_inline or ''` |
| Sheet1/7/5 | `data['_object_'].date.strftime('%d/%m/%Y') if data['_object_'].date else ''` |
| Sheet1/11/1 | `str(index + 1)` |
| Sheet1/11/2 | `line.name or ''` |
| Sheet1/11/3 | `line.account_id.code or ''` |
| Sheet1/11/4 | `data['_tools_'].formatLang(line.debit or 0,0) if line.debit else ''` |
| Sheet1/11/5 | `data['_tools_'].formatLang(line.credit or 0, 0) if line.credit else ''` |
| Sheet1/13/4 | `data['_tools_'].formatLang(sum(line.debit or 0 for line in data['_object_'].line_ids),0) if sum(line.debit or 0 for line in data['_object_'].line_ids) else ''` |
| Sheet1/13/5 | `data['_tools_'].formatLang(sum(line.credit or 0 for line in data['_object_'].line_ids),0) if sum(line.credit or 0 for line in data['_object_'].line_ids) else ''` |
| Sheet1/15/1 | `data._object_.with_context(lang='vi_VN').currency_id.amount_to_text(sum(line.debit or 0 for line in data['_object_'].line_ids)).capitalize() if data._object_.currency_id else ''` |

## Nhãn tĩnh

CHỨNG TỪ KẾ TOÁN, STT, Diễn giải, Tài khoản, Phát sinh nợ, Phát sinh có, Cộng, Người lập, Kế toán trưởng, (Ký, họ tên), (Ký, họ tên)

## Điều kiện (if)

## custom_report()
- cc1_frm `pms-scm-frm/cc1_frm/models/account_move.py:64` (account.move) nhánh=không; khớp báo cáo này=False; khóa=['account_credit', 'label']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 10
- Không thấy trường thiếu.
- NHIỀU BẢN GHI `data['_object_'].line_ids.partner_id`: đọc `partner_id` sau `line_ids` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `data['_object_'].invoice_line_ids.partner_id`: đọc `partner_id` sau `invoice_line_ids` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- Phát hiện từ mẫu: Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô) (pms-scm-frm/cc1_frm/templates/chung_tu_ke_toan_template.ods: line_ids.partner_id, invoice_line_ids.partner_id)
