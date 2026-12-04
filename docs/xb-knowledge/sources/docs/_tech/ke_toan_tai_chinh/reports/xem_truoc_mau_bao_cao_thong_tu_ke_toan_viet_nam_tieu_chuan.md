# Hồ sơ kỹ thuật: Xem trước Mẫu Báo cáo Thông tư Kế toán Việt Nam Tiêu chuẩn

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e0e4aebdef12363a0e6b743b1a79131c`). Không chép code.

- report_id: `l10n_vn_xb:report_accounting_circular_external_preview_action`; loại: In chứng từ; model/xmlid: `l10n_vn_xb.report_accounting_circular_external_preview_action`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/xem_truoc_mau_bao_cao_thong_tu_ke_toan_viet_nam_tieu_chuan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb` | có | có | xboss/hcm/l10n_vn_xb/views/report_accounting_circular_external_layout_standard.xml record l10n_vn_xb.report_accounting_circular_external_preview_action |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/l10n_vn_xb/views/report_accounting_circular_external_layout_standard.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: l10n_vn_xb:report_accounting_circular_external_preview_action

- Model: `res.company`; report_type: `qweb-pdf`; report_name: `l10n_vn_xb.preview_accounting_circular_external_report_standard`; output_file: `-`
- print_report_name: `-`
- Lớp action: l10n_vn_xb (xboss/hcm/l10n_vn_xb/views/report_accounting_circular_external_layout_standard.xml)

## QWeb
- Template: `l10n_vn_xb.preview_accounting_circular_external_report_standard`; t-call: ['l10n_vn_xb.accounting_circular_external_layout_standard', 'l10n_vn_xb.accounting_circular_page_desc_layout_c133', 'l10n_vn_xb.accounting_circular_page_desc_layout_c200', 'web.html_container']
- Chuỗi kế thừa: l10n_vn_xb.preview_accounting_circular_external_report_standard (xboss/hcm/l10n_vn_xb/views/report_accounting_circular_external_layout_standard.xml)

Vòng lặp: 

Ô in ra:
- `{'tag': 't', 't-value': 'doc'}`
- `{'tag': 't', 't-value': 'o.company_id.sudo()'}`
- `{'tag': 't', 't-value': 'res_company'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 1
- MISSING `o.company_id.sudo`: model `res.company` không có `company_id` trong source
- Phát hiện từ mẫu: Mẫu in dùng trường không có trong source (o.company_id.sudo) (mẫu in)
