# Hồ sơ kỹ thuật: Chênh lệch giá ĐMH và hóa đơn NCC

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `20567ae44f80ecf2809c4ad3987d3aff`). Không chép code.

- report_id: `xb_purchase_stock:purchase.bill.price.diff.report`; loại: Phân tích (SQL view); model/xmlid: `purchase.bill.price.diff.report`
- Tài liệu người dùng: `mua_hang/reports/chenh_lech_gia_dmh_va_hoa_don_ncc.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_purchase_stock` | có | có | pms-scm-frm/xb_purchase_stock/report/purchase_bill_price_diff_report.py:7 PurchaseBillPriceDiffReport |

## 2. Điểm vào

- actions: `xb_purchase_stock.action_purchase_bill_price_diff_report`
- Bảng nguồn SQL: `account_move`, `account_move_line`, `purchase_order`, `purchase_order_line`, `res_company`, `stock_move`, `stock_picking`, `stock_picking_type`, `uom_uom`

## 6. File nguồn

- `pms-scm-frm/xb_purchase_stock/report/purchase_bill_price_diff_report.py`
