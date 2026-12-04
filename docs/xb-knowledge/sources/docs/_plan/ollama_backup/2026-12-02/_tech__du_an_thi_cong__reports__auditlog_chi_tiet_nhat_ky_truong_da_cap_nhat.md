# Hồ sơ kỹ thuật: Auditlog - Chi tiết nhật ký (trường đã cập nhật)

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `103bc87f6af857ebea811f3e4c94eb5d`). Không chép code.

- report_id: `auditlog:auditlog.log.line.view`; loại: Phân tích (SQL view); model/xmlid: `auditlog.log.line.view`
- Tài liệu người dùng: `du_an_thi_cong/reports/auditlog_chi_tiet_nhat_ky_truong_da_cap_nhat.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `auditlog` | có | có | xboss/core/auditlog/models/auditlog_log_line_view.py:4 AuditlogLogLineView |

## 2. Điểm vào

- Menu `auditlog.menu_auditlog_line`: Cài đặt → Kỹ thuật → Kiểm toán → Dòng nhật ký (nhóm `-`)
- actions: `auditlog.action_auditlog_line`

## 6. File nguồn

- `xboss/core/auditlog/models/auditlog_log_line_view.py`
