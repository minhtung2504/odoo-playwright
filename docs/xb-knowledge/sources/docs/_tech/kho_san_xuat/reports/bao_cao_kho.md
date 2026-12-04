# Hồ sơ kỹ thuật: Báo cáo kho

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `510eb3cec23b1c13e69f3b5ec15a0373`). Không chép code.

- report_id: `xb_stock:stock.report`; loại: Phân tích (SQL view); model/xmlid: `stock.report`
- Tài liệu người dùng: `kho_san_xuat/reports/bao_cao_kho.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_stock` | có | có | pms-scm-frm/xb_stock/report/stock_report.py:5 StockReport |

## 2. Điểm vào

- Menu `xb_stock.stock_report_menu`: Tồn kho → Báo cáo → Phân tích kho (nhóm `-`)
- actions: `xb_stock.stock_report_action`
- Bảng nguồn SQL: `date_trunc`, `product_category`, `product_product`, `product_template`, `stock_location`, `stock_picking`, `stock_picking_type`, `stock_warehouse`, `tmp_sp`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `pms-scm-frm/xb_stock/report/stock_report.py`
