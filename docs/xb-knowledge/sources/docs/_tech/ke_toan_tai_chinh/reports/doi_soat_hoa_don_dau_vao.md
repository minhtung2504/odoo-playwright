# Hồ sơ kỹ thuật: Đối soát hóa đơn đầu vào

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `5c1648473210ef95e69c8de7746884d4`). Không chép code.

- report_id: `l10n_vn_xb_einvoice_sync_base:action_einvoice_board`; loại: Màn hình JS (client action); model/xmlid: `l10n_vn_xb_einvoice_sync_base.action_einvoice_board`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/doi_soat_hoa_don_dau_vao.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_einvoice_sync_base` | có | có | pms-scm-frm/l10n_vn_xb_einvoice_sync_base/static/src/js/components/einvoice_board/einvoice_board.js |

## 2. Điểm vào

- Menu `l10n_vn_xb_einvoice_sync_base.menu_einvoice_board`: Kế toán → Nhà cung cấp → Đối soát hóa đơn đầu vào (nhóm `account.group_account_manager`)
- Menu `xb_purchase_vendor_bill_ocr.menu_einvoice_board_purchase`: Mua hàng → Control → Đối soát hóa đơn đầu vào (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_einvoice_sync_base.action_einvoice_board`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_einvoice_sync_base/static/src/js/components/einvoice_board/einvoice_board.js`
- `pms-scm-frm/l10n_vn_xb_einvoice_sync_base/views/einvoice_board_action.xml`
