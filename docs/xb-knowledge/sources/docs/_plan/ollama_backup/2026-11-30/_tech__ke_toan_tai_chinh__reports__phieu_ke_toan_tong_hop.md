# Hồ sơ kỹ thuật: Phiếu kế toán tổng hợp

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `ecccdcbea0178567e25e1b6a7b669c6d`). Không chép code.

- report_id: `cc1_account_report:action_print_phieu_ke_toan_tong_hop`; loại: In chứng từ; model/xmlid: `cc1_account_report.action_print_phieu_ke_toan_tong_hop`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/phieu_ke_toan_tong_hop.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_account_report` | có | có | cc1/cc1_account_report/data/ir_actions_report_data.xml record cc1_account_report.action_print_phieu_ke_toan_tong_hop |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_account_report/data/ir_actions_report_data.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_account_report:action_print_phieu_ke_toan_tong_hop

- Model: `account.move`; report_type: `controller`; report_name: `phieu_ke_toan_tong_hop`; output_file: `xlsx`
- print_report_name: `'phieu_ke_toan_tong_hop'`
- Lớp action: cc1_account_report (cc1/cc1_account_report/data/ir_actions_report_data.xml)
- File mẫu: `cc1/cc1_account_report/templates/ods/phieu_ke_toan_tong_hop_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `idx, line in enumerate(data._object_.line_ids.search([('id', 'in', data._object_.line_ids.ids), ('display_type', 'not in', ['line_section', 'line_note'])], order='line_group, debit desc, credit'))` (sheet Sheet1, hàng thân 13)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | id | `line.id or ''` |
| 2 | DIỄN GIẢI / name | `line.name or ''` |
| 3 | MÃ KH / partner_ref | `line.partner_id.ref or ''` |
| 4 | TÊN KH / partner_name | `line.partner_id.name or ''` |
| 5 | VỤ VIỆC / analytic.construction_plan | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_accounts_by_keys_plan(['analytic.department_plan'])).mapped('code')))` |
| 6 | TK / account_code | `line.account_id.code or ''` |
| 7 | PHÁT SINH NỢ / debit | `line.debit or 0` |
| 8 | PHÁT SINH CÓ / credit | `line.credit or 0` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/2/2 | `data._object_.company_id.name or ''` |
| Sheet1/3/2 | `data._object_.company_id.partner_id.contact_address_inline or ''` |
| Sheet1/5/2 | `data['_object_'].date.strftime('NGÀY %d THÁNG %m NĂM %Y') if data['_object_'].date else ''` |
| Sheet1/6/8 | `(data['_object_'][data._object_.company_id.payment_order_report_seq] or '') if data._object_.company_id.payment_order_report_seq else ''` |
| Sheet1/7/2 | `data._object_.partner_id.name or data._object_.line_ids.mapped('partner_id')[:1].name or ''` |
| Sheet1/13/1 | `line.id or ''` |
| Sheet1/13/2 | `line.name or ''` |
| Sheet1/13/3 | `line.partner_id.ref or ''` |
| Sheet1/13/4 | `line.partner_id.name or ''` |
| Sheet1/13/5 | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_accounts_by_keys_plan(['analytic.department_plan'])).mapped('code')))` |
| Sheet1/13/6 | `line.account_id.code or ''` |
| Sheet1/13/7 | `line.debit or 0` |
| Sheet1/13/8 | `line.credit or 0` |
| Sheet1/18/2 | `data._object_.with_context(lang='vi_VN').currency_id.amount_to_text(sum(data['_object_'].line_ids.mapped('debit'))).capitalize() if data._object_.currency_id else ''` |
| Sheet1/20/2 | `data['_object_'].ref or ''` |

## Nhãn tĩnh

phieu_ke_toan_tong_hop, PHIẾU KẾ TOÁN TỔNG HỢP, DIỄN GIẢI, MÃ KH, TÊN KH, VỤ VIỆC, TK, PHÁT SINH NỢ, PHÁT SINH CÓ, id, name, partner_ref, partner_name, analytic.construction_plan, account_code, debit, credit, start_lines, end_lines, TỔNG CỘNG, 0, 0, Ngày …….., tháng …….., năm …….., KẾ TOÁN TRƯỞNG, NGƯỜI LẬP, (Ký, họ tên), (Ký, họ tên)

## Điều kiện (if)

## custom_report()
- cc1_frm `pms-scm-frm/cc1_frm/models/account_move.py:64` (account.move) nhánh=không; khớp báo cáo này=False; khóa=['account_credit', 'label']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 4
- Không thấy trường thiếu.
