# Hồ sơ kỹ thuật: Hồ sơ rủi ro

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `9410aa878087aca1ca0ed1e0ef0bdbfe`). Không chép code.

- report_id: `oi_risk_management:oi_risk.risk_profile_wizard`; loại: Wizard (PDF/Excel); model/xmlid: `oi_risk.risk_profile_wizard`
- Tài liệu người dùng: `he_thong_cntt/reports/ho_so_rui_ro.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `oi_risk_management` | có | có | xboss/core/oi_risk_management/models/wizards.py:37 RiskProfileWizard<br>xboss/core/oi_risk_management/report/report_risk_profile.py:10 ReportRiskProfileWizard<br>xboss/core/oi_risk_management/report/report_risk_profile.xml record oi_risk_management.action_report_risk_profile_wizard<br>xboss/core/oi_risk_management/views/reports.xml record oi_risk_management.risk_profile_view<br>xboss/core/oi_risk_management/views/reports.xml record oi_risk_management.risk_profile_wizard<br>xboss/core/oi_risk_management/views/reports.xml record oi_risk_management.risk_profile_wizard_action |

## 2. Điểm vào

- Menu `oi_risk_management.risk_profile_menu`: Quản lý rủi ro → Báo cáo → Hồ sơ rủi ro (nhóm `-`)
- actions: `oi_risk_management.risk_profile_wizard_action`
- parsers: `report.oi_risk_management.report_risk_profile_wizard`
- In: `oi_risk_management.action_report_risk_profile_wizard` (qweb-html, template `oi_risk_management.report_risk_profile_wizard`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `group_class` | Nhóm phân loại | Selection | 'department' | True | - | - | xboss/core/oi_risk_management/models/wizards.py:41 |
| `department_id` | Phòng ban | Many2one | - | group_class == 'department' | - | group_class != 'department' | xboss/core/oi_risk_management/models/wizards.py:46 |
| `evaluation_risk_type` | Loại rủi ro đánh giá | Selection | - | True | - | - | xboss/core/oi_risk_management/models/wizards.py:47 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`report_action`

## 6. File nguồn

- `xboss/core/oi_risk_management/models/wizards.py`
- `xboss/core/oi_risk_management/report/report_risk_profile.py`
- `xboss/core/oi_risk_management/report/report_risk_profile.xml`
- `xboss/core/oi_risk_management/views/reports.xml`
