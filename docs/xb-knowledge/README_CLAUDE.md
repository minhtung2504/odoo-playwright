# Hướng dẫn tiếp nhận trên Claude

File này thuộc bản xuất dự án XB-KNOWLEDGE 1.0-beta sang Claude. Dùng tài liệu này để tra cứu hướng dẫn tiếp nhận trên claude; nội dung nguồn giữ nguyên mức độ tin cậy được tác giả công bố. [NGUỒN: chat hiện tại – yêu cầu xuất kiến thức]

1. Giải nén gói này; bắt đầu bằng SKILL.md, INVENTORY.md và AUDIT.md. Không giả định giao diện Claude sẽ tự giải nén hoặc tự đọc mọi file ZIP. [SUY LUẬN]
2. Nạp tài liệu thuộc phân hệ cần dùng từ sources/docs/ hoặc references/by-module/. Các bản tổng hợp rất dài; nếu vượt dung lượng nền tảng, chọn từng file nguồn thay vì cắt bỏ nội dung giữa file. [SUY LUẬN]
3. Khi cần dữ liệu, mở data/table-index.json hoặc data/workbook-index.json để tìm đúng CSV. Giữ nguyên sources/ để truy nguyên. [SUY LUẬN]
4. Đưa câu lệnh tiếp nhận: “Hãy đọc SKILL.md, INVENTORY.md và AUDIT.md trước. Chỉ khẳng định thông tin có nguồn; giữ trạng thái bản nháp; hỏi khi thiếu phân hệ hoặc kết quả mong đợi. Khi trả lời, ghi rõ file và mục nguồn; không suy ra tôi đã cung cấp toàn bộ lịch sử chat.” [SUY LUẬN]

Bộ xuất là kho tài liệu và dữ liệu, không phải bản sao nguyên trạng mọi khả năng hay toàn bộ bộ nhớ của ChatGPT. Những chat và dữ liệu ngoài nguồn được phép truy xuất chưa có trong gói. [SUY LUẬN]

## Bổ sung: kiến thức SCM end-to-end (thêm ngày 04/12/2026)

Phần này được thêm sau bản xuất gốc; các mục phía trên giữ nguyên.

- File: `XBOSS_SCM_E2E_KNOWLEDGE.md` (cùng thư mục). Nội dung: luồng BO → SO → PAKD → YCMH → PO → hóa đơn đầu vào → nhập kho → xuất kho → hóa đơn nháp đầu ra. Mỗi ý có nhãn [AS-IS], [DOC], [REF], [EXAMPLE], [VERIFY] hoặc [PROPOSED]; giữ nguyên nhãn khi trích dẫn.
- Đọc file này trước khi lập test cho luồng cung ứng phục vụ bán hàng. Muốn biết chi tiết một chứng từ thì mở nguồn gốc tương ứng:

| Chứng từ | Nguồn chi tiết trong `sources/docs/` |
|---|---|
| Toàn luồng | `quy_trinh/cung_ung_cho_ban_hang.md` (nguồn [DOC] của file SCM); `quy_trinh/mua_hang_rfq_den_thanh_toan.md` (nhánh mua) |
| BO | `ban_hang/models/sale_blanket_order.md`, `ban_hang/models/sale_blanket_order_wizard.md`, `_tech/SCM/sale_blanket_order.md` |
| SO | `ban_hang/models/sale_order.md`, `_tech/SCM/sale_order_line.md` |
| PAKD | `du_an_thi_cong/models/job_costing.md` |
| YCMH | `mua_hang/models/material_purchase_requisition.md` |
| PO | `mua_hang/models/purchase_order.md`, `_tech/SCM/purchase_order.md` |
| Nhập kho, xuất kho (Inventory) | `kho_san_xuat/models/stock_picking.md`, `kho_san_xuat/models/stock_picking_type.md`, `_tech/SCM/stock_picking.md`, `_tech/kho_san_xuat/stock_warehouse.md` |
| Hóa đơn mua, hóa đơn bán | `ke_toan_tai_chinh/models/nen_account_move.md` |

- Nếu file SCM và nguồn chi tiết nói khác nhau, giữ cả hai và ghi "⚠ MÂU THUẪN"; không sửa file SCM để chúng khớp nhau.
- Bằng chứng kiểm chứng (mã nguồn XBOSS, metadata môi trường test, kết quả chạy test) ghi ở `docs/scm/ke-hoach-automation-scm-e2e.md` của repo, không ghi đè vào file kiến thức.
