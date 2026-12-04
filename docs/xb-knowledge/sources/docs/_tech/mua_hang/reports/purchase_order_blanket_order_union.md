# Hồ sơ kỹ thuật: Purchase Order & Blanket Order Union

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `3e8e6e844aac8b58eb3269c5efdd5806`). Không chép code.

- report_id: `xb_purchase_requisition_request:purchase.order.requisition.union`; loại: Phân tích (SQL view); model/xmlid: `purchase.order.requisition.union`
- Tài liệu người dùng: `mua_hang/reports/purchase_order_blanket_order_union.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_purchase_requisition_request` | có | có | pms-scm-frm/xb_purchase_requisition_request/report/purchase_order_requisition_union.py:6 PurchaseOrderRequisitionUnion |

## 2. Điểm vào

- Bảng nguồn SQL: `purchase_order`, `purchase_requisition`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `pms-scm-frm/xb_purchase_requisition_request/report/purchase_order_requisition_union.py`
