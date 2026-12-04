# Hồ sơ kỹ thuật: Thẻ tài sản cố định (S23-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `dc8f6b5501caaa4f6d2105c52914858b`). Không chép code.

- report_id: `l10n_vn_xb_account_asset:account_asset_card`; loại: In chứng từ; model/xmlid: `l10n_vn_xb_account_asset.account_asset_card`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/the_tai_san_co_dinh_s23_dn_l10n_vn_xb_account_asset.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_asset` | có | có | pms-scm-frm/l10n_vn_xb_account_asset/views/report_view.xml record l10n_vn_xb_account_asset.account_asset_card |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_asset/views/report_view.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: l10n_vn_xb_account_asset:account_asset_card

- Model: `account.asset.asset`; report_type: `qweb-pdf`; report_name: `l10n_vn_xb_account_asset.account_asset_card_s23dn`; output_file: `-`
- print_report_name: `'Account Asset Card (S23-DN) - %s' % (object.name)`
- Lớp action: l10n_vn_xb_account_asset (pms-scm-frm/l10n_vn_xb_account_asset/views/report_view.xml)

## QWeb
- Template: `l10n_vn_xb_account_asset.account_asset_card_s23dn`; t-call: ['l10n_vn_xb_account_asset.account_asset_card_s23dn_document', 'web.html_container']
- Chuỗi kế thừa: l10n_vn_xb_account_asset.account_asset_card_s23dn (pms-scm-frm/l10n_vn_xb_account_asset/views/account_asset_card_s23dn.xml)

Vòng lặp: `doc in docs`

Ô in ra:

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
