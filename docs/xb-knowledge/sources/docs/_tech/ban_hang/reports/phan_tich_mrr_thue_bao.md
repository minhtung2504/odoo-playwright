# Hồ sơ kỹ thuật: Phân tích MRR thuê bao

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `bfd0f5378c145406b9c246655a3f9c50`). Không chép code.

- report_id: `xb_sale_subscription:sale.subscription.report`; loại: Phân tích (SQL view); model/xmlid: `sale.subscription.report`
- Tài liệu người dùng: `ban_hang/reports/phan_tich_mrr_thue_bao.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_sale_subscription` | không | có | pms-scm-frm/xb_sale_subscription/report/sale_subscription_report.py:4 SaleSubscriptionReport |

## 2. Điểm vào

- Menu `xb_sale_subscription.report_subscription_mrr_menu`: Thuê bao → Báo cáo → MRR (nhóm `-`)
- Menu `xb_sale_subscription.report_subscription_arr_menu`: Thuê bao → Báo cáo → ARR (nhóm `-`)
- actions: `xb_sale_subscription.mrr_subscription_action_window`, `xb_sale_subscription.sale_subscription_report_arr_action_window`

## 5. Cờ rủi ro (script)

`cr_execute`

## 6. File nguồn

- `pms-scm-frm/xb_sale_subscription/report/sale_subscription_report.py`
