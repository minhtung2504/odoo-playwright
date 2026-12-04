# Kế hoạch rà soát thuật ngữ từng file (Mua hàng, Bán hàng, Kế toán)

Cập nhật: 2026-11-07. Written for: BA và người phụ trách tài liệu theo dõi tiến độ.

## 1. Phạm vi
- **Nhóm Kế toán & Tài chính:** 37 file, khoảng 3740 dòng. Đã rà thuật ngữ một lượt (xem lịch sử sửa trong glossary), chưa rà từng dòng văn xuôi.
- **Nhóm Mua hàng và Bán hàng:** 13 file, khoảng 1091 dòng. Đã đọc các đoạn chính và quét thuật ngữ, chưa đọc hết.
- **Ngoài phạm vi:** các nhóm còn lại. Nếu cần, lập kế hoạch riêng theo cùng quy trình.

## 2. Tiêu chí rà soát cho từng file
Mỗi file được rà theo đúng thứ tự sau. Không sửa cấu trúc, chỉ sửa từ ngữ và nhãn.

1. **Nhãn trường và nút:** đối chiếu với bản dịch .po của module (lệnh `_plan/tools/po_labels.py`). Nếu .po chưa có nhãn, giữ tiếng Anh trong ngoặc và ghi "chưa có bản dịch". Không tự dịch nhãn giao diện.
2. **Thuật ngữ nghiệp vụ:** đối chiếu với các mục trong `_registry/glossary.md`:
   - Kế toán Việt Nam (mục "Kế toán Việt Nam: thuật ngữ chuẩn")
   - Mua hàng và bán hàng (mục "Mua hàng và bán hàng: thuật ngữ chuẩn")
   - Các quyết định đã chốt (mục "Quyết định thuật ngữ")
3. **Từ tiếng Anh trong câu văn:** chỉ giữ khi là nhãn giao diện hoặc tên kỹ thuật. Chuyển các cách gọi như VAT, Credit Note, Vendor, Customer thành cách gọi Việt Nam.
4. **Câu lặp nội bộ:** xóa mọi câu có "theo quy trình viết tài liệu" hoặc tương tự. Viết lại thành mô tả phạm vi ngắn.
5. **Dấu gạch dài (—) và ký hiệu:** không dùng trong văn xuôi; bảng và tiêu đề dùng dấu hai chấm hoặc ngoặc.
6. **Kiểm tra sau khi sửa:** grep các chuỗi đã biết sai (ví dụ "Hóa đơn hoàn", "Ngày hạch toán" khi nói về ngày vào sổ, "Định khoản", "CCCD" khi nói về công cụ dụng cụ, "Thuế VAT", "đơn khung" không kèm "hàng"). Đảm bảo không đổi nhãn nút đang khớp giao diện.
7. **Ghi nhận:** đánh dấu [x] trong bảng dưới. Điều gì không chắc thì ghi vào mục "Cần BA xác nhận" của file, không tự quyết.

Quy tắc sửa: chỉ ghi vào `XB-KNOWLEDGE/docs/`. Không sửa `.po`, không sửa mã nguồn module. Không commit.

## 3. Đợt làm việc
Mỗi đợt gồm tối đa 8 file, rà xong thì kiểm tra lại bằng grep rồi chuyển đợt.

### 3.1 Kế toán (đợt A1 đến A5)

**Đợt A1:** ke_toan_tai_chinh.md, abstract_loan_order.md, account_asset_asset.md, account_auto_transfer_model.md, account_business_offset.md, account_counterpart.md, account_payment.md, account_spread.md

**Đợt A2:** bank_statement_import.md, budget.md, budget_job_costing.md, einvoice_vn.md, employee_advance.md, expense_request.md, invoice_merge.md, job_cost_sheet.md

**Đợt A3:** loan_disbursement_bridge.md, loan_lending_order.md, nen_account_account.md, nen_account_analytic_account.md, nen_account_analytic_distribution_model.md, nen_account_analytic_plan.md, nen_account_bank_statement.md, nen_account_bank_statement_line.md

**Đợt A4:** nen_account_chart_template.md, nen_account_journal.md, nen_account_move.md, nen_account_move_line.md, nen_account_payment.md, nen_account_report.md, nen_account_report_column.md, nen_account_tax.md

**Đợt A5:** nen_re_loan_note.md, accounting_loan.md, accounting_spread.md, accounting_loan.md, accounting_spread.md

### 3.2 Mua hàng và bán hàng

**Đợt P1:** vendor_bill_ocr.md, sale_blanket_order.md, nen_purchase_order.md, nen_purchase_order_line.md, nen_sale_order.md, nen_sale_order_line.md, nen_product_supplierinfo.md

**Đợt P2:** nen_crm_lead.md, nen_product_return_reason.md, material_purchase_requisition.md, material_requisition.md, mua_hang.md, ban_hang.md

Thứ tự gợi ý: làm đợt P trước vì file ít, sau đó rà đợt A từ nhóm có nhiều thuật ngữ nhất (vay, phân bổ, thanh toán).

## 4. Điểm cần quyết định trước khi rà
1. **Đối soát PO và Đối chiếu PO:** giữ nhãn nút "Đối soát PO" (đúng giao diện) hay đổi cách gọi trong văn xuôi thành "đối chiếu PO"? Đề xuất: giữ nhãn nút, văn xuôi viết "đối chiếu với đơn mua".
2. **Đơn khung hay Hợp đồng khung:** .po ghi "Hợp đồng khung", tài liệu đã chọn "Đơn hàng khung". Đề xuất giữ "Đơn hàng khung", ghi chú nhãn .po ở glossary (đã có).
3. **Nhãn .po chưa dịch:** các nhãn như Billing Journal, Display Product Packaging. Cần BA đặt nhãn trước khi rà các file nen_*.
4. **Câu lặp "theo quy trình viết tài liệu":** còn trong khoảng 100 file ngoài hai nhóm này. Đề xuất xử lý bằng một lượt script riêng, không làm từng file.

## 5. Tiến độ

### 5.1 Kế toán
| STT | File | Số dòng | Đã rà | Ghi chú |
|---|---|---|---|---|
| 1 | [menus/ke_toan_tai_chinh.md](../ke_toan_tai_chinh/menus/ke_toan_tai_chinh.md) | 517 | [ ] | |
| 2 | [models/abstract_loan_order.md](../ke_toan_tai_chinh/models/abstract_loan_order.md) | 74 | [ ] | |
| 3 | [models/account_asset_asset.md](../ke_toan_tai_chinh/models/account_asset_asset.md) | 273 | [ ] | |
| 4 | [models/account_auto_transfer_model.md](../ke_toan_tai_chinh/models/account_auto_transfer_model.md) | 148 | [ ] | |
| 5 | [models/account_business_offset.md](../ke_toan_tai_chinh/models/account_business_offset.md) | 203 | [ ] | |
| 6 | [models/account_counterpart.md](../ke_toan_tai_chinh/models/account_counterpart.md) | 170 | [ ] | |
| 7 | [models/account_payment.md](../ke_toan_tai_chinh/models/account_payment.md) | 184 | [ ] | |
| 8 | [models/account_spread.md](../ke_toan_tai_chinh/models/account_spread.md) | 284 | [ ] | |
| 9 | [models/bank_statement_import.md](../ke_toan_tai_chinh/models/bank_statement_import.md) | 171 | [ ] | |
| 10 | [models/budget.md](../ke_toan_tai_chinh/models/budget.md) | 166 | [ ] | |
| 11 | [models/budget_job_costing.md](../du_an_thi_cong/models/budget_job_costing.md) | 106 | [ ] | |
| 12 | [models/einvoice_vn.md](../ke_toan_tai_chinh/models/einvoice_vn.md) | 188 | [ ] | |
| 13 | [models/employee_advance.md](../ke_toan_tai_chinh/models/employee_advance.md) | 113 | [ ] | |
| 14 | [models/expense_request.md](../ke_toan_tai_chinh/models/expense_request.md) | 188 | [ ] | |
| 15 | [models/invoice_merge.md](../ke_toan_tai_chinh/models/invoice_merge.md) | 82 | [ ] | |
| 16 | [models/job_cost_sheet.md](../ke_toan_tai_chinh/models/job_cost_sheet.md) | 116 | [ ] | |
| 17 | [models/loan_disbursement_bridge.md](../ke_toan_tai_chinh/models/loan_disbursement_bridge.md) | 133 | [ ] | |
| 18 | [models/loan_lending_order.md](../ke_toan_tai_chinh/models/loan_lending_order.md) | 192 | [ ] | |
| 19 | [models/nen_account_account.md](../ke_toan_tai_chinh/models/nen_account_account.md) | 23 | [ ] | |
| 20 | [models/nen_account_analytic_account.md](../ke_toan_tai_chinh/models/nen_account_analytic_account.md) | 19 | [ ] | |
| 21 | [models/nen_account_analytic_distribution_model.md](../ke_toan_tai_chinh/models/nen_account_analytic_distribution_model.md) | 20 | [ ] | |
| 22 | [models/nen_account_analytic_plan.md](../ke_toan_tai_chinh/models/nen_account_analytic_plan.md) | 20 | [ ] | |
| 23 | [models/nen_account_bank_statement.md](../ke_toan_tai_chinh/models/nen_account_bank_statement.md) | 19 | [ ] | |
| 24 | [models/nen_account_bank_statement_line.md](../ke_toan_tai_chinh/models/nen_account_bank_statement_line.md) | 19 | [ ] | |
| 25 | [models/nen_account_chart_template.md](../ke_toan_tai_chinh/models/nen_account_chart_template.md) | 23 | [ ] | |
| 26 | [models/nen_account_journal.md](../ke_toan_tai_chinh/models/nen_account_journal.md) | 21 | [ ] | |
| 27 | [models/nen_account_move.md](../ke_toan_tai_chinh/models/nen_account_move.md) | 51 | [ ] | |
| 28 | [models/nen_account_move_line.md](../ke_toan_tai_chinh/models/nen_account_move_line.md) | 26 | [ ] | |
| 29 | [models/nen_account_payment.md](../ke_toan_tai_chinh/models/nen_account_payment.md) | 19 | [ ] | |
| 30 | [models/nen_account_report.md](../ke_toan_tai_chinh/models/nen_account_report.md) | 27 | [ ] | |
| 31 | [models/nen_account_report_column.md](../ke_toan_tai_chinh/models/nen_account_report_column.md) | 19 | [ ] | |
| 32 | [models/nen_account_tax.md](../ke_toan_tai_chinh/models/nen_account_tax.md) | 19 | [ ] | |
| 33 | [models/nen_re_loan_note.md](../ke_toan_tai_chinh/models/nen_re_loan_note.md) | 19 | [ ] | |
| 34 | [reports/accounting_loan.md](../ke_toan_tai_chinh/reports/accounting_loan.md) | 18 | [ ] | |
| 35 | [reports/accounting_spread.md](../ke_toan_tai_chinh/reports/accounting_spread.md) | 20 | [ ] | |
| 36 | [security/accounting_loan.md](../ke_toan_tai_chinh/security/accounting_loan.md) | 21 | [ ] | |
| 37 | [security/accounting_spread.md](../ke_toan_tai_chinh/security/accounting_spread.md) | 29 | [ ] | |

### 5.2 Mua hàng và bán hàng
| STT | File | Số dòng | Đã rà | Ghi chú |
|---|---|---|---|---|
| 1 | [models/vendor_bill_ocr.md](../mua_hang/models/vendor_bill_ocr.md) | 162 | [x] | P1 đã rà; giữ nhãn nút giao diện |
| 2 | [models/sale_blanket_order.md](../ban_hang/models/sale_blanket_order.md) | 138 | [x] | P1 đã rà; giữ nhãn nút giao diện |
| 3 | [models/nen_purchase_order.md](../mua_hang/models/nen_purchase_order.md) | 103 | [x] | P1 đã rà; giữ nhãn nút giao diện |
| 4 | [models/nen_purchase_order_line.md](../mua_hang/models/nen_purchase_order_line.md) | 19 | [x] | P1 đã rà; giữ nhãn nút giao diện |
| 5 | [models/nen_sale_order.md](../ban_hang/models/nen_sale_order.md) | 128 | [x] | P1 đã rà; giữ nhãn nút giao diện |
| 6 | [models/nen_sale_order_line.md](../ban_hang/models/nen_sale_order_line.md) | 20 | [x] | P1 đã rà; giữ nhãn nút giao diện |
| 7 | [models/nen_product_supplierinfo.md](../mua_hang/models/nen_product_supplierinfo.md) | 19 | [x] | P1 đã rà; giữ nhãn nút giao diện |
| 8 | [models/nen_crm_lead.md](../ban_hang/models/nen_crm_lead.md) | 21 | [x] | P2 đã rà; nhãn trường theo .po; Lead/Cơ hội chưa thống nhất giữa hai module (cần BA) |
| 9 | [models/nen_product_return_reason.md](../mua_hang/models/nen_product_return_reason.md) | 20 | [x] | P2 đã rà; nhãn trường theo .po |
| 10 | [models/material_purchase_requisition.md](../mua_hang/models/material_purchase_requisition.md) | 137 | [x] | P2 đã rà; module chưa có .po nên nhãn giữ tiếng Anh; nhiều mục cần BA xác nhận |
| 11 | [models/material_requisition.md](../mua_hang/models/material_requisition.md) | 184 | [x] | P2 đã rà; nút và thông báo theo .po; sửa "Loại thao tác" thành "Loại hoạt động"; mục 14 không tồn tại (cần BA) |
| 12 | [menus/mua_hang.md](../mua_hang/menus/mua_hang.md) | 82 | [x] | P2 đã rà; không cần sửa; 9 nhãn chưa có bản dịch đã ghi |
| 13 | [menus/ban_hang.md](../ban_hang/menus/ban_hang.md) | 58 | [x] | P2 đã rà; không cần sửa; 3 nhãn chưa có bản dịch đã ghi |
