# Prompt: hoàn thiện tài liệu báo cáo chưa viết được

Dán một trong các khối dưới đây vào Claude Code (thư mục làm việc `/Users/macmini/Documents/Code`). Mỗi phiên làm 5 đến 8 báo cáo để giữ ngữ cảnh gọn; chạy lại prompt để làm tiếp hàng đợi.

## Vì sao bản cũ không viết được (tóm tắt)
- Báo cáo in loại `controller` (py3o) đặt toàn bộ cột trong file mẫu `.ods/.odt/.docx/.xlsx`. Đây là file zip nhị phân, mà `report_inventory.py` và `xb_report.py` chỉ đọc XML/Python. Vì vậy `columns.qweb_th` rỗng, mục 7 ghi "Không có cột khai báo tĩnh [?]", và Ollama tự bịa mục 5, 6 ("lọc theo loại tài khoản", "nhóm theo loại vật liệu").
- QWeb chỉ được lấy `<th>`, không có biểu thức `<td>`, template kế thừa hay `t-foreach`.
- `custom_report()` không được đọc vì `layers.where` của báo cáo in chỉ trỏ tới file XML.
- Báo cáo chạy bằng JS (client action) không nằm trong kiểm kê.
- Công cụ bổ sung: `_plan/tools/report_template_extract.py` (ra `_registry/report_templates.json`). `xb_report.py` đã dùng file này cho loại print.

## Khối 1: hoàn thiện báo cáo in (py3o, QWeb, fillpdf)

```
/xb-report-docs complete print

Phạm vi: báo cáo type=print trong XB-KNOWLEDGE/docs/_registry/reports.json có doc_status=none, hoặc doc có
"Không có cột khai báo tĩnh", hoặc có từ 3 ô [?] trở lên. Thứ tự theo §5 của skill (Kế toán > Dự án > Mua hàng > Bán hàng > HCNS).
Làm tối đa 6 báo cáo trong phiên này.

Bước làm cho mỗi báo cáo:
1. cd XB-KNOWLEDGE/docs/_plan/tools && python3 report_template_extract.py --report <report_id> --md
   (chạy --all-print một lần ở đầu phiên để làm mới _registry/report_templates.json).
2. Đọc theo references/print-report.md của skill:
   - controller: file mẫu (bảng cột theo vòng lặp, ô đầu và chân), mọi lớp custom_report() và nhánh report_name khớp,
     hàm Python được gọi trong biểu thức; luồng xb_report_office (zip khi in nhiều, tên file print_report_name).
   - qweb-pdf/qweb-html: template gốc + kế thừa, parser _get_report_values nếu có, t-call layout, paperformat.
     qweb-html có JS thì làm thêm theo references/client-js-report.md.
   - fillpdf: hàm điền field PDF (script chưa đọc được), lập bảng field PDF -> giá trị.
3. Xác minh từng dòng MISSING của field_check bằng cách mở model (tính _inherit mixin, _inherits). Đúng là thiếu thì đưa
   vào mục 13; [?] "cần in thử" nếu không chứng minh được hành vi khi in.
4. Áp danh mục kiểm tra ở mục 3 của references/print-report.md (Datetime UTC, đơn vị cứng, display_type, tổng tự cộng,
   sudo, groups_id, khóa custom_report không dùng).
5. Viết lại doc người dùng và _tech theo mẫu chuẩn ban_hang/reports/cc1_kdvt_01_bm06_steel_material_quotation_trading.md.
   Cặp xlsx/pdf dùng chung file mẫu: viết đầy đủ bản xlsx; bản pdf chỉ ghi khác biệt và link sang.
   Đặt nguon: claude (hoặc ollama+claude nếu giữ lại đoạn đúng của bản Ollama), cap_nhat: hôm nay.
6. Ví dụ số liệu tính lại bằng Python. Lint theo §3 bước 8 của skill.
7. Phát hiện mới ghi vào _registry/finding_codes.json (mã HT-<lĩnh vực>-<n> nối tiếp số cuối).

Cuối phiên: chạy python3 report_inventory.py --no-xlsx, báo bảng: báo cáo | trước (số [?]) | sau | phát hiện mới | việc còn [?].
Không chạy odoo-bin hay cập nhật module. Không bịa nhãn, tên trường hay dữ liệu.
```

## Khối 2: báo cáo chạy bằng JS (client action)

```
/xb-report-docs complete client_js

1. Liệt kê ir.actions.client trong xboss-odoo (trừ odoo/ và hotfix/) có tag là báo cáo hoặc dashboard số liệu
   (ví dụ af_stock_age_report, hr_ninebox_performance.ninebox_performance_report, cumulative_dashboard,
   indicator_dashboard, setu_cash_flow_forecasting_dashboard). Đối chiếu với file module đã cài; bỏ module chưa cài.
   Trình danh sách cho tôi chọn trước khi viết.
2. Với mỗi tag được chọn: python3 XB-KNOWLEDGE/docs/_plan/tools/report_template_extract.py --client-tag <tag>
3. Làm theo references/client-js-report.md: lần 4 tầng cho mỗi bộ lọc (ô OWL/jQuery -> options JS -> hàm Python -> domain/SQL),
   cột từ template server (main_template/line_template) hoặc OWL, so sánh màn hình / PDF / Excel qua handler và route,
   rủi ro route/sudo theo odoo-web-security.
4. Doc đặt ở <lĩnh vực>/reports/<slug>.md, front matter thêm loai_bao_cao: client_js và client_tag: <tag>.
```

## Khối 3: duyệt lại bản nháp Ollama loại khác (wizard, account.report, SQL view)

```
/xb-report-docs review

Hàng đợi: doc nguon: ollama có từ 3 ô [?] trở lên, loại wizard > account_report_custom > account_report_formula > sql_view,
theo thứ tự ưu tiên §5. Làm tối đa 5 báo cáo. Sửa trực tiếp, đổi nguon thành ollama+claude, rồi chạy report_inventory.py --no-xlsx.
```

## Khối 4: trang web/portal và màn hình JS (duyệt bản nháp từ task Ollama)

```
/xb-report-docs review web_page client_js

Hàng đợi: báo cáo type=web_page hoặc client_js trong _registry/reports.json có nguon: ollama.
Mẫu chuẩn: du_an_thi_cong/reports/kpi_san_luong_doanh_thu_kpi_board.md và kpi_dong_tien_thu_chi_kpi_board_cashflow.md.
Mỗi báo cáo:
1. python3 _plan/tools/report_template_extract.py --report <id> --md   (web_page)
   python3 _plan/tools/report_template_extract.py --client-tag <tag>   (client_js)
2. Làm đủ ba phần theo references/web-page-report.md: trường dữ liệu (7.1 bảng, 7.2 thẻ/biểu đồ/đồng hồ),
   nơi tập hợp dữ liệu (mục 5, đọc từng câu SQL), logic cảnh báo (mục 8.2: ngưỡng, nhãn, màu, chỗ dùng, câu nhận xét).
3. Ví dụ: trích hàm thuần của module bằng ast và chạy trên số minh họa; chỉ ra chỗ hai nơi tính lệch nhau.
4. Có version_mismatch thì thêm khối Lưu ý phiên bản (SKILL.md §2.8) và đọc README các hotfix cùng tên.
Làm tối đa 3 báo cáo mỗi phiên.
```

## Hiện trạng tại 2026-11-30
| Loại | Cần làm lại |
|---|---|
| print (controller 68, qweb-pdf 40, qweb-html 10, fillpdf 19) | 136 (118 nháp Ollama + 18 chưa có) |
| account_report_custom | 42 |
| sql_view | 26 |
| wizard | 21 |
| account_report_formula | 13 |
| web_page | 4 (2 đã viết tay: KPI Board; 2 đã tạo task Ollama) |
| client_js | 10 (đã tạo task Ollama 925–935) |

Ứng viên phát hiện từ field_check còn mở: `odoo_job_costing_management:print_note_report` (`project.task` không có `user_id`, `memo`), `xb_business_trip_approval:business_trip_request_report` (`location`), `l10n_vn_xb:report_accounting_circular_external_preview_action` (`company_id` trên `res.company`).

59 báo cáo thuộc 13 module có bản cài mới hơn source (cờ `version_mismatch` trong `reports.json`), nhiều nhất: l10n_vn_xb_account_reports (17), l10n_vn_cc1_account_reports (14), cc1_hcm_recruitment (9). Cần cập nhật source trước khi duyệt các doc này.
