# Hồ sơ kỹ thuật: UNC chung (BIDV, SHB, VCB, VTB) (A5)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `2b0c0e9b6d66083168b24cddaae2ffa5`). Không chép code.

- report_id: `xb_account_reports:action_print_unc_dungchung_a5_template_pdf`; loại: In chứng từ; model/xmlid: `xb_account_reports.action_print_unc_dungchung_a5_template_pdf`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/unc_chung_bidv_shb_vcb_vtb_a5.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports` | có | có | pms-scm-frm/xb_account_reports/data/ir_actions_report_data.xml record xb_account_reports.action_print_unc_dungchung_a5_template_pdf |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/xb_account_reports/data/ir_actions_report_data.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_account_reports:action_print_unc_dungchung_a5_template_pdf

- Model: `account.payment`; report_type: `fillpdf`; report_name: `unc_dungchung_a5_template_pdf`; output_file: `-`
- print_report_name: `'UNC_Chung'`
- Lớp action: xb_account_reports (pms-scm-frm/xb_account_reports/data/ir_actions_report_data.xml)

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
