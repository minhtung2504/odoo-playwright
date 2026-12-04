# Hồ sơ kỹ thuật: Phân tích tài sản

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `7565615c707e730e26cd4d890a333e55`). Không chép code.

- report_id: `xb_account_asset:asset.asset.report`; loại: Phân tích (SQL view); model/xmlid: `asset.asset.report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/phan_tich_tai_san.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_asset` | có | có | pms-scm-frm/xb_account_asset/report/account_asset_report.py:4 AssetAssetReport |
| `xb_stock_asset` | có | có | pms-scm-frm/xb_stock_asset/reports/account_asset_report.py:4 AssetAssetReport |
| `xb_stock_asset_equipment` | có | có | pms-scm-frm/xb_stock_asset_equipment/reports/account_asset_report.py:4 AssetAssetReport |

## 2. Điểm vào

- Menu `xb_account_asset.menu_action_asset_asset_report`: Kế toán → Báo cáo → Báo cáo phân tích → Tài sản (nhóm `-`)
- actions: `xb_account_asset.action_asset_asset_report`
- Bảng nguồn SQL: `account_asset_asset`, `account_asset_depreciation_line`, `account_move`, `maintenance_equipment`, `stock_lot`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `pms-scm-frm/xb_account_asset/report/account_asset_report.py`
- `pms-scm-frm/xb_stock_asset/reports/account_asset_report.py`
- `pms-scm-frm/xb_stock_asset_equipment/reports/account_asset_report.py`
