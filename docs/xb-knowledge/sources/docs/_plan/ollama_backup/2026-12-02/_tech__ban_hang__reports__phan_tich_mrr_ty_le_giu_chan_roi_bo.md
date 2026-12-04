# Hồ sơ kỹ thuật: Phân tích MRR tỷ lệ giữ chân/rời bỏ

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `77889f771d622371d039fa42000bb39c`). Không chép code.

- report_id: `xb_sale_subscription:subscr.mrr.churn.retention.report`; loại: Phân tích (SQL view); model/xmlid: `subscr.mrr.churn.retention.report`
- Tài liệu người dùng: `ban_hang/reports/phan_tich_mrr_ty_le_giu_chan_roi_bo.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_sale_subscription` | không | có | pms-scm-frm/xb_sale_subscription/report/subscr_mrr_churn_retention_report.py:16 SubscrMRRChurnRetentionReport |

## 2. Điểm vào

- Menu `xb_sale_subscription.revenue_retention_rate_report_menu`: Thuê bao → Báo cáo → Tỷ lệ duy trì → Tỷ lệ doanh thu duy trì (nhóm `-`)
- Menu `xb_sale_subscription.revenue_churn_rate_report_menu`: Thuê bao → Báo cáo → Tỷ lệ rời bỏ → Tỷ lệ doanh thu rời bỏ (nhóm `-`)
- actions: `xb_sale_subscription.subscr_mrr_churn_retention_report_action_retention`, `xb_sale_subscription.subscr_mrr_churn_retention_report_action_churn`
- Bảng nguồn SQL: `sale_order`, `sale_order_log`

## 6. File nguồn

- `pms-scm-frm/xb_sale_subscription/report/subscr_mrr_churn_retention_report.py`
