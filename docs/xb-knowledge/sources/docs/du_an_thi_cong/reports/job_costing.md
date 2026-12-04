---
title: Job Costing
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: odoo_job_costing_management:job_costing_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Job Costing

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Job Costing được sử dụng để theo dõi và tổng hợp chi phí cho các đơn hàng hoặc dự án cụ thể. Báo cáo này phục vụ bộ phận quản lý dự án và bộ phận kế toán để kiểm soát chi phí vật tư, nhân công và chi phí chung. Dữ liệu được trích xuất từ các chứng từ tính toán chi phí công việc (Job Costing).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Job Costing được trích xuất từ dữ liệu của mẫu Job Costing.

*   Hệ thống duyệt qua danh sách các bản ghi Job Costing được chọn để in.
*   Với mỗi bản ghi, hệ thống sinh ra các dòng dữ liệu từ các danh sách liên kết bao gồm: `job_cost_line_ids`, `job_labour_line_ids`, `job_overhead_line_ids`, `purchase_order_line_ids`, `timesheet_line_ids` và `account_invoice_line_ids`.
*   Các dòng con thuộc `job_labour_line_ids` và `job_overhead_line_ids` được hiển thị dựa trên các bảng tương ứng trong mẫu in.
*   Các dòng thuộc `purchase_order_line_ids`, `timesheet_line_ids` và `account_invoice_line_ids` được lọc và hiển thị theo cấu trúc bảng riêng của từng loại dữ liệu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Job Costing được cấu trúc với các phần chính như sau:

Phần đầu
Phần này hiển thị các thông tin chung của chứng từ bao gồm:
*   Tên
*   Ngày tạo
*   Dự án
*   Ngày đóng
*   Tài khoản phân tích
*   Người tạo
*   Đơn hàng
*   Tiền tệ
*   Vấn đề
*   Công ty
*   Khách hàng
*   Mô tả

Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu chi tiết theo thứ tự chứng từ được chọn. Báo cáo bao gồm các nhóm dữ liệu sau:
*   Dòng vật tư: Hiển thị các cột Ngày, Loại công việc, Sản phẩm, Mô tả, Tham chiếu, Số lượng, Đơn vị tính, Giá vốn, Số lượng thực tế mua, Số lượng hóa đơn thực tế và Tổng chi phí.
*   Dòng nhân công: Hiển thị các cột Ngày, Loại công việc, Sản phẩm, Mô tả, Tham chiếu, Giờ, Giá vốn, Số giờ chấm công thực tế và Tổng.
*   Dòng chi phí chung: Hiển thị các cột Ngày, Loại công việc, Sản phẩm, Mô tả, Tham chiếu, Cơ sở, Số lượng, Giá vốn, Số lượng thực tế mua, Số lượng hóa đơn thực tế và Tổng.
*   Dòng đơn mua: Hiển thị các cột Đơn hàng, Ngày đặt hàng, Mô tả, Chi phí công việc, Dòng chi phí công việc, Nhà cung cấp, Sản phẩm, Số lượng, Đơn vị tính, Đơn giá và Tổng.
*   Dòng chấm công: Hiển thị các cột Ngày, Người dùng, Mô tả, Giờ bắt đầu, Giờ kết thúc, Chi phí công việc, Dòng chi phí công việc, Dự án, Công việc và Thời lượng.

Phần cuối
Phần cuối báo cáo hiển thị các dòng tổng hợp:
*   Tổng chi phí vật tư
*   Tổng chi phí nhân công
*   Tổng chi phí chung
*   Tổng chi phí

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Date | Date | `t-field=material_line.date` | Ngày của dòng chi phí vật tư. | Lấy từ trường ngày của dòng vật tư. | Ngày của dòng vật tư (material_line.date) | [Code] |
| Job Type | Job Type | `t-field=material_line.job_type_id.name` | Loại công việc của dòng vật tư. | Lấy từ tên loại công việc của dòng vật tư. | Loại công việc của dòng vật tư (material_line.job_type_id.name) | [Code] |
| Product | Product | `t-field=material_line.product_id.name` | Sản phẩm của dòng vật tư. | Lấy từ tên sản phẩm của dòng vật tư. | Sản phẩm của dòng vật tư (material_line.product_id.name) | [Code] |
| Description | Description | `t-field=material_line.description` | Mô tả của dòng vật tư. | Lấy từ trường mô tả của dòng vật tư. | Mô tả của dòng vật tư (material_line.description) | [Code] |
| Reference | Reference | `t-field=material_line.reference` | Số tham chiếu của dòng vật tư. | Lấy từ trường reference của dòng vật tư. | Số tham chiếu (material_line.reference) | [Code] |
| Quantity | Quantity | `t-field=material_line.product_qty ; t-field=material_line.uom_id` | Số lượng vật tư. | Lấy từ trường product_qty và uom_id của dòng vật tư. | Số lượng (material_line.product_qty, material_line.uom_id) | [Code] |
| Cost / Unit | Cost / Unit | `t-field=material_line.cost_price` | Giá thành đơn vị của vật tư | Lấy từ giá thành của dòng vật tư | Giá thành đơn vị của vật tư (material_line.cost_price) | [Code] |
| Actual Purchased Quantity | Actual Purchased Quantity | `t-field=material_line.actual_quantity` | Số lượng thực tế đã mua | Lấy từ trường Số lượng thực tế trên dòng vật tư | Số lượng thực tế (material_line.actual_quantity) | [Code] |
| Actual Invoice Quantity | Actual Invoice Quantity | `t-field=material_line.actual_invoice_quantity` | Số lượng hóa đơn thực tế. | Lấy từ trường actual_invoice_quantity của dòng vật tư. | Số lượng hóa đơn thực tế (material_line.actual_invoice_quantity) | [Code] |
| Total | Total | `t-field=material_line.total_cost` | Tổng cộng. | Lấy từ trường total_cost của dòng vật tư. | Tổng cộng (material_line.total_cost) | [Code] |
| Date | Date | `t-field=labor_line.date` | Ngày. | Lấy từ trường date của dòng lao động. | Ngày (labor_line.date) | [Code] |
| Job Type | Job Type | `t-field=labor_line.job_type_id.name` | Loại công việc. | Lấy từ trường name của loại công việc (job_type_id.name) thuộc dòng lao động. | Loại công việc (labor_line.job_type_id.name) | [Code] |
| Product | Product | `t-field=labor_line.product_id.name` | Tên sản phẩm của dòng nhân công. | Lấy từ trường sản phẩm của dòng nhân công. | Sản phẩm (labor_line.product_id.name) | [Code] |
| Description | Description | `t-field=labor_line.description` | Mô tả của dòng nhân công. | Lấy từ trường mô tả của dòng nhân công. | Mô tả (labor_line.description) | [Code] |
| Reference | Reference | `t-field=labor_line.reference` | Số tham chiếu của dòng nhân công. | Lấy từ trường số tham chiếu của dòng nhân công. | Số tham chiếu (labor_line.reference) | [Code] |
| Hours | Hours | `t-esc='%02d:%02d' % (int(str(labor_line.hours).split('.')[0]), int(float(str('%.2f' % labor_line.hours).split('.')[1])/1` | Thời gian làm việc. | Tính toán từ trường giờ làm việc của dòng nhân công. | Giờ làm việc (labor_line.hours) | [Code] |
| Cost / Unit | Cost / Unit | `t-field=labor_line.cost_price` | Cho biết đơn giá của dòng chi phí nhân công. | Lấy giá trị từ trường cost_price của dòng nhân công. | Đơn giá (labor_line.cost_price) | [Code] |
| Actual Timesheet hours | Actual Timesheet hours | `t-esc='%02d:%02d' % (int(str(labor_line.actual_hour).split('.')[0]), int(float(str('%.2f' % labor_line.actual_hour).spli` | Cho biết thời gian làm việc thực tế của dòng nhân công. | Tính toán từ trường actual_hour bằng cách tách phần giờ và phần phút. | Thời gian làm việc thực tế (labor_line.actual_hour) | [Code] |
| Total | Total | `t-esc=labor_line.total_cost` | Cho biết tổng chi phí của dòng nhân công. | Lấy giá trị từ trường total_cost của dòng nhân công. | Tổng chi phí (labor_line.total_cost) | [Code] |
| Date | Date | `t-field=overhead_line.date` | Cho biết ngày của dòng chi phí quản lý. | Lấy giá trị từ trường date của dòng chi phí quản lý. | Ngày (overhead_line.date) | [Code] |
| Job Type | Job Type | `t-field=overhead_line.job_type_id.name` | Cho biết loại công việc. | Lấy từ trường job_type_id.name của dòng overhead. | Loại công việc (job_type_id.name) | [Code] |
| Product | Product | `t-field=overhead_line.product_id.name` | Tên sản phẩm của dòng chi phí chung | Lấy từ trường Tên sản phẩm trên dòng chi phí chung | Tên sản phẩm (overhead_line.product_id.name) | [Code] |
| Description | Description | `t-field=overhead_line.description` | [?] | [?] | [?] | [?] |
| Reference | Reference | `t-field=overhead_line.reference` | [?] | [?] | [?] | [?] |
| Basis | Basis | `t-field=overhead_line.basis` | Cơ sở tính toán cho dòng chi phí chung. | Lấy từ trường basis của dòng chi phí chung. | Cơ sở (overhead_line.basis) | [Code] |
| Quantity | Quantity | `t-field=overhead_line.product_qty` | Số lượng sản phẩm trong dòng chi phí chung. | Lấy từ trường product_qty của dòng chi phí chung. | Số lượng (overhead_line.product_qty) | [Code] |
| Cost / Unit | Cost / Unit | `t-field=overhead_line.cost_price` | Đơn giá của dòng chi phí chung. | Lấy từ trường cost_price của dòng chi phí chung. | Đơn giá (overhead_line.cost_price) | [Code] |
| Actual Purchased Quantity | Actual Purchased Quantity | `t-field=overhead_line.actual_quantity` | Số lượng thực tế đã mua cho dòng chi phí chung. | Lấy từ trường actual_quantity của dòng chi phí chung. | Số lượng thực tế đã mua (overhead_line.actual_quantity) | [Code] |
| Actual Invoice Quantity | Actual Invoice Quantity | `t-field=overhead_line.actual_invoice_quantity` | Số lượng hóa đơn thực tế. | Lấy từ trường actual_invoice_quantity của dòng chi phí chung. | Số lượng hóa đơn thực tế (actual_invoice_quantity) | [Code] |
| Total | Total | `t-esc=overhead_line.total_cost` | Tổng chi phí. | Lấy từ trường total_cost của dòng chi phí chung. | Tổng (total_cost) | [Code] |
| Order | Order | `t-field=po_line.order_id.name` | Tên đơn hàng. | Lấy từ trường name của đơn hàng liên kết với dòng đơn mua. | Đơn hàng (order_id.name) | [Code] |
| Order Date | Order Date | `t-field=po_line.date_order` | Ngày đặt hàng. | Lấy từ trường date_order của đơn hàng liên kết với dòng đơn mua. | Ngày đặt hàng (date_order) | [Code] |
| Description | Description | `t-field=po_line.name` | Mô tả dòng hàng của đơn mua hàng. | Lấy từ trường Description của dòng đơn mua hàng. | Mô tả dòng đơn mua hàng (po_line.name) | [Code] |
| Job Cost | Job Cost | `t-field=po_line.job_cost_id.name` | Tên của loại chi phí công việc | Lấy từ trường Tên trên bản ghi Loại chi phí công việc | Tên (po_line.job_cost_id.name) | [Code] |
| Job Cost Line | Job Cost Line | `t-field=po_line.job_cost_line_id.description` | Mô tả của dòng chi phí công việc | Lấy từ trường Mô tả của dòng chi phí công việc | Mô tả của dòng chi phí công việc (description) | [Code] |
| Vendor | Vendor | `t-field=po_line.partner_id.name` | Tên nhà cung cấp | Lấy từ trường tên của đối tác liên quan đến dòng hàng hóa trên đơn mua hàng | Tên nhà cung cấp (po_line.partner_id.name) | [Code] |
| Product | Product | `t-field=po_line.product_id.name` | Cho biết tên sản phẩm. | Lấy từ trường sản phẩm (product_id.name). | Tên sản phẩm (product_id.name) | [Code] |
| Quantity | Quantity | `t-field=po_line.product_qty ; t-field=po_line.product_uom` | Cho biết số lượng. | Lấy từ trường số lượng sản phẩm (product_qty) và đơn vị tính (product_uom). | Số lượng sản phẩm (product_qty) và đơn vị tính (product_uom) | [Code] |
| Unit Price | Unit Price | `t-field=po_line.price_unit` | Cho biết đơn giá. | Lấy từ trường đơn giá (price_unit). | Đơn giá (price_unit) | [Code] |
| Total | Total | `t-field=po_line.price_subtotal ; t-field=po_line.price_total` | Cho biết tổng cộng. | Lấy từ trường tổng tiền (price_subtotal) và tổng tiền (price_total). | Tổng tiền (price_subtotal) và tổng tiền (price_total) | [Code] |
| Date | Date | `t-field=timesheet_line.date` | Ngày của dòng thời gian. | Lấy từ trường ngày của dòng thời gian. | Ngày của dòng thời gian (timesheet_line.date) | [Code] |
| User | User | `t-field=timesheet_line.user_id.name` | Người dùng thực hiện. | Lấy từ tên người dùng của dòng thời gian. | Người dùng (timesheet_line.user_id.name) | [Code] |
| Description | Description | `t-field=timesheet_line.name` | Mô tả của dòng thời gian. | Lấy từ trường mô tả của dòng thời gian. | Mô tả (timesheet_line.name) | [Code] |
| Start Time | Start Time | `t-esc='%02d:%02d' % (int(str(timesheet_line.start_time).split('.')[0]), int(float(str('%.2f' % timesheet_line.start_time` | Thời gian bắt đầu. | Tính toán từ trường thời gian bắt đầu của dòng thời gian. | Thời gian bắt đầu (timesheet_line.start_time) | [Code] |
| End Time | End Time | `t-esc='%02d:%02d' % (int(str(timesheet_line.end_time).split('.')[0]), int(float(str('%.2f' % timesheet_line.end_time).sp` | Thời điểm kết thúc công việc. | Lấy từ trường end_time của dòng timesheet. | Thời điểm kết thúc (timesheet_line.end_time) | [Code] |
| Job Cost | Job Cost | `t-field=timesheet_line.job_cost_id.name` | Tên chi phí công việc. | Lấy từ trường job_cost_id của dòng timesheet. | Chi phí công việc (timesheet_line.job_cost_id.name) | [Code] |
| Job Cost Line | Job Cost Line | `t-field=timesheet_line.job_cost_line_id.description` | Mô tả dòng chi phí công việc. | Lấy từ trường job_cost_line_id của dòng timesheet. | Dòng chi phí công việc (timesheet_line.job_cost_line_id.description) | [Code] |
| Project | Project | `t-field=timesheet_line.project_id.name` | Tên dự án. | Lấy từ trường project_id của dòng timesheet. | Dự án (timesheet_line.project_id.name) | [Code] |
| Task | Task | `t-field=timesheet_line.task_id.name` | Tên của công việc. | Lấy từ trường task_id.name. | Tên của công việc (task_id.name) | [Code] |
| Duration | Duration | `t-esc='%02d:%02d' % (int(str(timesheet_line.unit_amount).split('.')[0]), int(float(str('%.2f' % timesheet_line.unit_amou` | [?] | Tính bằng cách lấy phần nguyên của unit_amount làm giờ và phần thập phân của unit_amount nhân 100 rồi chia cho 60 để lấy phút. | Thời lượng thực hiện (unit_amount) | [Code] |
| Vendor | Vendor | `t-field=invoice_line.partner_id.name` | Tên nhà cung cấp | Lấy từ tên của đối tác liên quan đến dòng hóa đơn. | Tên nhà cung cấp (invoice_line.partner_id.name) | [Code] |
| Description | Description | `t-field=invoice_line.name` | [?] | Lấy từ trường name. | Mô tả nội dung (name) | [Code] |
| Product | Product | `t-field=invoice_line.product_id.name` | Tên sản phẩm. | Lấy từ trường tên sản phẩm (product_id.name). | Tên sản phẩm (product_id.name) | [Code] |
| Job Cost | Job Cost | `t-field=invoice_line.job_cost_id.name` | Tên chi phí công việc. | Lấy từ trường tên chi phí công việc (job_cost_id.name). | Tên chi phí công việc (job_cost_id.name) | [Code] |
| Job Cost Line | Job Cost Line | `t-field=invoice_line.job_cost_line_id.description` | Mô tả dòng chi phí công việc. | Lấy từ trường mô tả dòng chi phí công việc (job_cost_line_id.description). | Mô tả dòng chi phí công việc (job_cost_line_id.description) | [Code] |
| Account | Account | `t-field=invoice_line.account_id.name` | Tên tài khoản. | Lấy từ trường tên tài khoản (account_id.name). | Tên tài khoản (account_id.name) | [Code] |
| Analytic Account | Analytic Account | - | Cho biết tài khoản phân tích của dòng hóa đơn. | Lấy từ trường analytic_id trên dòng hóa đơn. | Tài khoản phân tích (analytic_id) | [Code] |
| Quantity | Quantity | `t-field=invoice_line.quantity ; t-field=invoice_line.product_uom_id.name` | Cho biết số lượng của dòng hóa đơn. | Lấy từ trường quantity trên dòng hóa đơn và hiển thị kèm tên đơn vị tính từ product_uom_id. | Số lượng (quantity) | [Code] |
| Unit Price | Unit Price | `t-field=invoice_line.price_unit` | Cho biết đơn giá của dòng hóa đơn. | Lấy từ trường price_unit trên dòng hóa đơn. | Đơn giá (price_unit) | [Code] |
| Discount | Discount | `t-field=invoice_line.discount` | Cho biết mức chiết khấu của dòng hóa đơn. | Lấy từ trường discount trên dòng hóa đơn. | Chiết khấu (discount) | [Code] |
| Total Amount | Total Amount | `t-field=invoice_line.price_subtotal` | Tổng số tiền của dòng hóa đơn. | Lấy từ trường giá trị của dòng hóa đơn. | Tổng số tiền (invoice_line.price_subtotal) | [Code] |
| Date | Date | `t-field=labor_line.date` | Ngày của dòng chi phí lao động | Lấy từ trường Ngày trên dòng chi phí lao động | Ngày (labor_line.date) | [Code] |
| Job Type | Job Type | `t-field=labor_line.job_type_id.name` | Loại công việc | Lấy từ tên của loại công việc được chọn trên dòng công việc. | Tên loại công việc (job_type_id.name) | [Code] |
| Product | Product | `t-field=labor_line.product_id.name` | Tên sản phẩm của dòng công việc | Lấy từ trường Tên sản phẩm của dòng công việc | Tên sản phẩm (labor_line.product_id.name) | [Code] |
| Description | Description | `t-field=labor_line.description` | Mô tả chi tiết cho dòng chi phí công lao động. | Lấy từ trường mô tả của dòng công lao động. | Mô tả (labor_line.description) | [Code] |
| Reference | Reference | `t-field=labor_line.reference` | Số tham chiếu cho dòng chi phí công lao động. | Lấy từ trường tham chiếu của dòng công lao động. | Số tham chiếu (labor_line.reference) | [Code] |
| Planned Qty | Planned Qty | `t-field=labor_line.product_qty ; t-field=labor_line.uom_id` | Số lượng dự kiến cho dòng chi phí công lao động. | Lấy từ trường số lượng sản phẩm và đơn vị tính của dòng công lao động. | Số lượng dự kiến (labor_line.product_qty, labor_line.uom_id) | [Code] |
| Cost / Unit | Cost / Unit | `t-field=labor_line.cost_price` | Đơn giá cho dòng chi phí công lao động. | Lấy từ trường đơn giá của dòng công lao động. | Đơn giá (labor_line.cost_price) | [Code] |
| Actual Timesheet hours | Actual Timesheet hours | `t-esc=labor_line.actual_hour` | Số giờ làm việc thực tế trên bảng lương. | Lấy từ trường actual_hour của dòng lao động. | Số giờ thực tế (labor_line.actual_hour) | [Code] |
| Actual Purchased Quantity | Actual Purchased Quantity | `t-field=labor_line.actual_quantity` | [?] | [?] | [?] | [?] |
| Actual Vendor Bill Quantity | Actual Vendor Bill Quantity | `t-field=labor_line.actual_invoice_quantity` | Số lượng hóa đơn thực tế của nhà cung cấp | Lấy từ trường Số lượng hóa đơn thực tế trên dòng sản phẩm của hóa đơn | Số lượng hóa đơn thực tế (labor_line.actual_invoice_quantity) | [Code] |
| Total | Total | `t-esc=labor_line.total_cost` | [?] | [?] | [?] | [?] |
| Date | Date | `t-field=labor_line.date` | Ngày của dòng chi phí nhân công. | Lấy từ trường date của dòng chi phí nhân công. | Ngày của dòng chi phí nhân công (labor_line.date) | [Code] |
| Job Type | Job Type | `t-field=labor_line.job_type_id.name` | [?] | Lấy từ tên của loại công việc thuộc dòng chi phí nhân công. | Loại công việc của dòng chi phí nhân công (labor_line.job_type_id.name) | [Code] |
| Product | Product | `t-field=labor_line.product_id.name` | Sản phẩm của dòng chi phí nhân công. | Lấy từ tên sản phẩm thuộc dòng chi phí nhân công. | Sản phẩm của dòng chi phí nhân công (labor_line.product_id.name) | [Code] |
| Description | Description | `t-field=labor_line.description` | Mô tả của dòng chi phí nhân công. | Lấy từ trường mô tả của dòng chi phí nhân công. | Mô tả của dòng chi phí nhân công (labor_line.description) | [Code] |
| Reference | Reference | `t-field=labor_line.reference` | Số tham chiếu của dòng nhân công. | Lấy từ trường reference của dòng nhân công. | Số tham chiếu (labor_line.reference) | [Code] |
| Hours | Hours | `t-esc=labor_line.hours` | Số giờ làm việc. | Tính toán dựa trên giá trị hours của dòng nhân công và định dạng thành HH:mm. | Số giờ (labor_line.hours) | [Code] |
| Cost / Unit | Cost / Unit | `t-field=labor_line.cost_price` | Đơn giá chi phí. | Lấy từ trường cost_price của dòng nhân công. | Đơn giá (labor_line.cost_price) | [Code] |
| Actual Timesheet hours | Actual Timesheet hours | `t-esc=labor_line.actual_hour` | Số giờ làm việc thực tế từ bảng chấm công. | Tính toán dựa trên giá trị actual_hour của dòng nhân công và định dạng thành HH:mm. | Số giờ chấm công thực tế (labor_line.actual_hour) | [Code] |
| Total | Total | `t-esc=labor_line.total_cost` | Tổng chi phí của dòng công việc. | Lấy giá trị từ trường total_cost của dòng công việc. | Tổng chi phí (labor_line.total_cost) | [Code] |
| Date | Date | `t-field=material_line.date` | Ngày của dòng vật tư | Lấy từ trường Ngày trên dòng vật tư | Ngày (material_line.date) | [Code] |
| Job Type | Job Type | `t-field=material_line.job_type_id.name` | Loại công việc | Lấy từ tên của loại công việc được chọn cho dòng vật tư. | Tên loại công việc (material_line.job_type_id.name) | [Code] |
| Product | Product | `t-field=material_line.product_id.name` | Tên sản phẩm của dòng vật tư | Lấy từ trường Tên sản phẩm trên dòng vật tư | Tên sản phẩm (material_line.product_id.name) | [Code] |
| Description | Description | `t-field=material_line.description` | Mô tả chi tiết cho dòng vật tư. | Lấy từ trường mô tả của dòng vật tư. | Mô tả dòng vật tư (material_line.description) | [Code] |
| Total | Total | `t-field=material_line.total_cost` | Tổng chi phí của dòng vật tư. | Lấy từ trường tổng chi phí của dòng vật tư. | Tổng chi phí (material_line.total_cost) | [Code] |
| Actual Purchased Cost | Actual Purchased Cost | `t-field=material_line.actual_purchase_cost` | Chi phí mua hàng thực tế. | [?] | Chi phí mua hàng thực tế (material_line.actual_purchase_cost) | [Code] |
| Actual Invoice Cost | Actual Invoice Cost | `t-field=material_line.actual_vendor_cost` | Chi phí hóa đơn thực tế. | Lấy từ trường chi phí hóa đơn thực tế của dòng vật tư. | Chi phí hóa đơn thực tế (material_line.actual_vendor_cost) | [Code] |
| Date | Date | `t-field=labor_line.date` | Ngày của dòng chi phí nhân công. | Lấy từ trường date của dòng chi phí nhân công. | Ngày của dòng chi phí nhân công (labor_line.date) | [Code] |
| Job Type | Job Type | `t-field=labor_line.job_type_id.name` | [?] | Lấy từ tên của loại công việc thuộc dòng chi phí nhân công. | Loại công việc của dòng chi phí nhân công (labor_line.job_type_id.name) | [Code] |
| Product | Product | `t-field=labor_line.product_id.name` | Sản phẩm của dòng chi phí nhân công. | Lấy từ tên của sản phẩm thuộc dòng chi phí nhân công. | Sản phẩm của dòng chi phí nhân công (labor_line.product_id.name) | [Code] |
| Description | Description | `t-field=labor_line.description` | Mô tả của dòng chi phí nhân công. | Lấy từ trường mô tả của dòng chi phí nhân công. | Mô tả của dòng chi phí nhân công (labor_line.description) | [Code] |
| Hours | Hours | `t-esc='%02d:%02d' % (int(str(labor_line.hours).split('.')[0]), int(float(str('%.2f' % labor_line.hours).split('.')[1])/1` | Thời gian làm việc. | Lấy phần nguyên của giờ và phần thập phân của phút từ trường hours (labor_line.hours). | Số giờ làm việc (labor_line.hours) | [Code] |
| Total | Total | `t-field=labor_line.actual_timesheet_cost` | Tổng cộng. | Lấy giá trị từ trường actual_timesheet_cost. | Tổng (actual_timesheet_cost) | [Code] |
| Actual Timesheet Cost | Actual Timesheet Cost | `t-esc=labor_line.total_cost` | Chi phí bảng chấm công thực tế. | Lấy giá trị từ trường total_cost. | Chi phí bảng chấm công thực tế (total_cost) | [Code] |
| Date | Date | `t-field=overhead_line.date` | Ngày. | Lấy giá trị từ trường date của dòng overhead. | Ngày (overhead_line.date) | [Code] |
| Job Type | Job Type | `t-field=overhead_line.job_type_id.name` | Cho biết loại công việc. | Lấy từ trường job_type_id.name. | Loại công việc (job_type_id.name) | [Code] |
| Product | Product | `t-field=overhead_line.product_id.name` | Cho biết sản phẩm. | Lấy từ trường product_id.name. | Sản phẩm (product_id.name) | [Code] |
| Description | Description | `t-field=overhead_line.description` | Cho biết mô tả. | Lấy từ trường description. | Mô tả (description) | [Code] |
| Basis | Basis | `t-field=overhead_line.basis` | Cho biết cơ sở. | Lấy từ trường basis. | Cơ sở (basis) | [Code] |
| Quantity | Quantity | `t-field=overhead_line.product_qty` | Số lượng sản phẩm trong dòng chi phí chung. | Lấy từ trường product_qty của dòng chi phí chung. | Số lượng sản phẩm (product_qty) | [Code] |
| Total | Total | `t-esc=overhead_line.total_cost` | [?] | [?] | [?] | [?] |
| Actual Purchased Cost | Actual Purchased Cost | `t-field=overhead_line.actual_purchase_cost` | Chi phí mua hàng thực tế của các dòng chi phí chung | Lấy giá trị từ trường Chi phí mua hàng thực tế trên dòng chi phí chung | Chi phí mua hàng thực tế (actual_purchase_cost) | [Code] |
| Actual Invoice Cost | Actual Invoice Cost | `t-field=overhead_line.actual_vendor_cost` | Chi phí hóa đơn thực tế | Lấy từ trường Chi phí nhà cung cấp thực tế trên dòng chi phí chung | Chi phí nhà cung cấp thực tế (actual_vendor_cost) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Date | Job Type | Product | Description | Reference | Quantity | Cost / Unit | Actual Purchased Quantity | Actual Invoice Quantity | Total | Date | Job Type | Product | Description | Reference | Hours | Cost / Unit | Actual Timesheet hours | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | Lắp ráp | Ống thép | Cung cấp vật tư | REF001 | 10 | 100 | 10 | 10 | 1000 | 01/01/2024 | Gia công | Nhân công A | Làm việc | REF002 | 08:00 | 50 | 08:00 | 400 |
| 02/01/2024 | Kiểm tra | Bulong | Mua bổ sung | REF003 | 50 | 2 | 50 | 50 | 100 | 02/01/2024 | Kiểm tra | Nhân công B | Kiểm tra | REF004 | 04:00 | 30 | 04:00 | 120 |
| 03/01/2024 | Hoàn thiện | Sơn | Sơn bề mặt | REF005 | 20 | 10 | 20 | 20 | 200 | 03/01/2024 | Hoàn thiện | Nhân công C | Sơn | REF006 | 02:00 | 40 | 02:00 | 80 |

1000 = 10 * 100
100 = 50 * 2
200 = 20 * 10
400 = 08:00 * 50 (Số liệu minh họa)
120 = 04:00 * 30 (Số liệu minh họa)
80 = 02:00 * 40 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Date lấy từ đâu?
Lấy từ trường ngày của dòng vật tư. Nguồn: Ngày của dòng vật tư. Xem mục 7.

#### Cột Job Type lấy từ đâu?
Lấy từ tên loại công việc của dòng vật tư. Nguồn: Loại công việc của dòng vật tư. Xem mục 7.

#### Cột Product lấy từ đâu?
Lấy từ tên sản phẩm của dòng vật tư. Nguồn: Sản phẩm của dòng vật tư. Xem mục 7.

#### Cột Description lấy từ đâu?
Lấy từ trường mô tả của dòng vật tư. Nguồn: Mô tả của dòng vật tư. Xem mục 7.

#### Cột Reference lấy từ đâu?
Lấy từ trường reference của dòng vật tư. Nguồn: Số tham chiếu. Xem mục 7.

#### Vì sao báo cáo Job Costing không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo Job Costing không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
