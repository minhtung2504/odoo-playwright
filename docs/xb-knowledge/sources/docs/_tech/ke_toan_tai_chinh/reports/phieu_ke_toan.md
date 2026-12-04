# Hồ sơ kỹ thuật: Phiếu kế toán

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `10e8e5f9c4cd2d20de6ad116017d7103`). Không chép code.

- report_id: `l10n_vn_xb:act_report_account_move_journal_entry`; loại: In chứng từ; model/xmlid: `l10n_vn_xb.act_report_account_move_journal_entry`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/phieu_ke_toan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb` | có | có | xboss/hcm/l10n_vn_xb/reports/account_move_report_journal_entry.py:4 ReportJournalEntry<br>xboss/hcm/l10n_vn_xb/views/report.xml record l10n_vn_xb.act_report_account_move_journal_entry |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/l10n_vn_xb/reports/account_move_report_journal_entry.py`
- `xboss/hcm/l10n_vn_xb/views/report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: l10n_vn_xb:act_report_account_move_journal_entry

- Model: `account.move`; report_type: `qweb-pdf`; report_name: `l10n_vn_xb.report_account_move_journal_entry`; output_file: `-`
- print_report_name: `-`
- Lớp action: l10n_vn_xb (xboss/hcm/l10n_vn_xb/views/report.xml)

## QWeb
- Template: `l10n_vn_xb.report_account_move_journal_entry`; t-call: ['l10n_vn_xb.report_account_move_journal_entry_document', 'web.html_container']
- Chuỗi kế thừa: l10n_vn_xb.report_account_move_journal_entry (xboss/hcm/l10n_vn_xb/views/report_account_move.xml)

Vòng lặp: `o in docs`

Ô in ra:
- `{'tag': 't', 't-value': 'o.env.user.lang'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 1
- Không thấy trường thiếu.
