# Hồ sơ kỹ thuật: [CC1-KDVT-01-BM06] Steel Material Quotation (Trading)

Viết bởi Claude ngày 2026-11-30 từ source và file mẫu, dữ kiện mẫu trích bằng `_plan/tools/report_template_extract.py`. Không chép code.

- report_id: `cc1_sale_report:act_report_bao_gia_vat_tu_thep_trading`; loại: In chứng từ, `report_type=controller` (py3o, `xb_report_office`); model `sale.order`.
- Tài liệu người dùng: `ban_hang/reports/cc1_kdvt_01_bm06_steel_material_quotation_trading.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Vai trò | Vị trí |
|---|---|---|---|
| `cc1_sale_report` | có | Khai báo action, file mẫu, `custom_report()` | `pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml:33`, `data/ir_attachment_data.xml:16`, `models/sale_order.py:6` |
| `xb_report` | có | `custom_report()` gốc trên `base`: trả `_object_`, `_user_`, `_tools_` | `xboss/report/xb_report/models/get_data_export.py:135` |
| `xb_report_office` | có | Engine py3o, route tải, thêm `amount_to_text_vn`, `BLANK_IMAGE` | `xboss/report/xb_report_office/models/report.py:15,46`, `controllers/main.py:43,70`, `models/base.py:14` |
| `cc1_report` | có | `res.company._get_str_company_address_for_report` | `pms-scm-frm/cc1_report/models/res_company.py:22` |

## 2. Điểm vào và luồng
1. Nút In (binding `sale.model_sale_order`, `binding_type=report`). Action: `report_name=bao_gia_vat_tu_thep_trading`, `template_id=cc1_sale_report.template_bao_gia_thep_trading`, `output_file=xlsx`, không `groups_id`, không `template_multi_doc`.
2. Web client gọi `report_download` với `report_type=controller` (`controllers/main.py:70`): đặt `context.report_name`, browse docids. Một bản ghi: `data = {o: docs, data: docs.custom_report()}` → `render_report` (py3o `Template.render`) → `convert_file` sang xlsx. Nhiều bản ghi: zip, mỗi bản một file, tên theo `print_report_name`.
3. `custom_report()` (cc1_sale_report) gọi `super()`, luôn đặt `index_map`; các nhánh theo `report_name` chỉ khớp `cc1_sale_order_quotation`, `cc1_bao_gia_vat_tu_thep`, `cc1_bao_gia_vat_tu_thep_va_khac_trading(_pdf)`. Báo cáo này không khớp nhánh nào; mẫu cũng không dùng khóa riêng nào ngoài `data['_object_']`. `employee_id.sudo()` có chạy nhưng kết quả không được mẫu dùng.

## 3. File mẫu
`pms-scm-frm/cc1_sale_report/templates/template_bao_gia_thep_trading.ods`, Sheet1. Bản PDF (`act_report_bao_gia_vat_tu_thep_trading_pdf`) dùng chung file này.

| Ô | Nội dung |
|---|---|
| R1 C4 | `company_id.name` upper, `company_id._get_str_company_address_for_report()`, `company_id.partner_id.vat`; logo `company_id._get_base64_str_logo_for_report()` (py3o.image) |
| R6 C11 | `date_order.strftime("%d/%m/%Y")`; `date_order` là Datetime UTC, không qua `context_timestamp` |
| R7 C4 | `partner_id.name` upper |
| R8 C4 | `contract_project_id.name` (sale_customer_contract_odoo), `construction_package` (xb_job_costing_management) |
| R13–R15 | `for line in order_line` (không lọc `display_type`); `_order = order_id, sequence, wbs_sort_key, id` (xb_job_costing_management/models/sale_order.py:121) |
| R14 C3..C11 | `product_template_id.name`, `name`, `secondary_qty` nếu `use_secondary_unit`, `product_template_id.length` nếu > 0, `product_uom_qty/secondary_qty`, `product_uom_qty`, `price_unit`, `price_subtotal`, `note` |
| R16 | `sum(secondary_qty if use_secondary_unit)`, `sum(order_line.product_uom_qty)`, `amount_untaxed` |
| R17, R18 | `amount_tax`, `amount_total` |
| R19–R23 | `for line in quotation_note_ids` (xb_sale_notes, `_order = sequence, id`), `if line.content`: `note_type_id.name`, `content` |

Nguồn field: `secondary_qty`, `use_secondary_unit` (related `product_id.is_secondary_unit`) ở `gt_secondary_uom/models/sale_order.py:19-33`; `length` ở `xb_product_dimensions/models/product_template.py:8`; `note` (Char) đến từ `wbs.code.mixin` (`xb_job_costing_management/models/wbs_code_mixin.py:14`), sale.order.line kế thừa mixin này ở `xb_job_costing_management/models/sale_order.py:120`; cột `note` `optional="hide"` ở `xb_job_costing_management/views/sale_order_views.xml:19`.

Kiểm tra trường bằng extractor: 23 chuỗi thuộc tính, không thiếu trường.

## 4. Phát hiện
| Mã | Khóa | Ghi chú |
|---|---|---|
| HT-BH-009 | `sale.order\|report_datetime_utc\|…template_bao_gia_thep_trading.ods\|date_order` | strftime trên Datetime UTC |
| HT-BH-010 | `…\|report_uom_not_converted\|…\|product_uom_qty` | Nhãn "Kg" nhưng in số lượng theo `product_uom` |
| HT-BH-011 | `…\|report_section_lines_printed\|…\|order_line` | Không lọc `display_type in (line_section, line_note)` |
| HT-BH-012 | `…\|report_index_map_unused\|…\|index_map` | `custom_report` tính `index_map` nhưng mẫu không có cột STT |

## 5. File nguồn
- `pms-scm-frm/cc1_sale_report/reports/sale_order_report.xml`
- `pms-scm-frm/cc1_sale_report/data/ir_attachment_data.xml`
- `pms-scm-frm/cc1_sale_report/templates/template_bao_gia_thep_trading.ods`
- `pms-scm-frm/cc1_sale_report/models/sale_order.py`
- `xboss/report/xb_report_office/controllers/main.py`, `models/report.py`, `models/base.py`
- `xboss/report/xb_report/models/get_data_export.py`
