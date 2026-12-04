---
title: Other Materials JCS (TRADING - XLSX)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_pms_report:act_report_other_materials_jcs_xlsx
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Other Materials JCS (TRADING - XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Other Materials JCS (TRADING - XLSX) được sử dụng để quản lý và theo dõi danh mục vật tư, chi phí phát sinh trong quá trình thi công dự án. Báo cáo này phục vụ cho bộ phận quản lý dự án và bộ phận kinh doanh để kiểm soát khối lượng vật tư thực tế so với kế hoạch. Dữ liệu được trích xuất từ các chứng từ liên quan đến chi phí và vật tư của dự án.

### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| Tên công ty | Company | `company_id.name` | Tên đơn vị chủ quản | Lấy từ tên công ty | Tên công ty (`company_id.name`) |
| Địa chỉ công ty | Company Address | `company_id._get_str_company_address_for_report()` | Địa chỉ trụ sở | Lấy từ địa chỉ công ty | Địa chỉ công ty (`company_id._get_str_company_address_for_report()`) |
| Số | Number | `number` | Số hiệu chứng từ | Lấy từ số chứng từ | Số (`number`) |
| Ngày tạo | Create Date | `create_date` | Ngày lập chứng từ | Lấy từ ngày tạo | Ngày tạo (`create_date`) |
| Tên dự án | Project Name | `project_id.name` | Tên dự án thi công | Lấy từ tên dự án | Tên dự án (`project_id.name`) |
| Hạn mức tín dụng | Credit Limit | `credit_limit` | Số dư hạn mức | Lấy từ trường hạn mức | Hạn mức tín dụng (`credit_limit`) |
| Mô tả | Description | `description` | Nội dung mô tả | Lấy từ mô tả | Mô tả (`description`) |
| Tên đối tác | Partner Name | `partner_id.name` | Tên đơn vị đối tác | Lấy từ tên đối tác | Tên đối tác (`partner_id.name`) |
| Tổng nợ phải thu | Total Receivable Debt | `total_receivable_debt` | Tổng nợ phải thu | Lấy từ tổng nợ phải thu | Tổng nợ phải thu (`total_receivable_debt`) |
| Tên đối tác (danh sách) | Partner Names | `partner_names` | Danh sách đối tác | Lấy từ danh sách đối tác | Tên đối tác (`partner_names`) |
| Nợ hiện tại | Current Debt | `current_debt` | Số nợ hiện tại | Lấy từ nợ hiện tại | Nợ hiện tại (`current_debt`) |
| Nợ quá hạn | Overdue Debt | `overdue_debt` | Số nợ quá hạn | Lấy từ nợ quá hạn | Nợ quá hạn (`overdue_debt`) |
| Điều khoản thanh toán | Payment Term | `sale_order_id.payment_term_id.name` | Điều khoản thanh toán | Lấy từ tên điều khoản thanh toán | Điều khoản thanh toán (`sale_order_id.payment_term_id.name`) |
| Tên điều khoản thanh toán | Payment Term Names | `payment_term_names` | Danh sách điều khoản | Lấy từ danh sách điều khoản | Tên điều khoản thanh toán (`payment_term_names`) |
| Tổng vật tư | Material Total | `material_total` | Tổng giá trị vật tư | Lấy từ tổng vật tư | Tổng vật tư (`material_total`) |
| Tổng chi phí phát sinh (không bao gồm CPTC, CPVH) | Total Overhead Cost (Excluding CPTC, CPVH) | `sum(job_overhead_line_ids.filtered(lambda x: x.job_type_id.code not in ('CPTC', 'CPVH')).mapped('total_cost'))` | Tổng chi phí phát sinh loại khác | Tổng giá trị của các dòng chi phí phát sinh có mã loại không thuộc CPTC và CPVH | Tổng chi phí phát sinh (`job_overhead_line_ids.filtered(lambda x: x.job_type_id.code not in ('CPTC', 'CPVH')).mapped('total_cost')`) |
| Tổng chi phí phát sinh (CPVH) | Total Overhead Cost (CPVH) | `sum(job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPVH').mapped('total_cost'))` | Tổng chi phí phát sinh loại CPVH | Tổng giá trị của các dòng chi phí phát sinh có mã loại là CPVH | Tổng chi phí phát sinh (`job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPVH').mapped('total_cost')`) |
| Tổng chi phí phát sinh (CPTC) | Total Overhead Cost (CPTC) | `sum(job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPTC').mapped('total_cost'))` | Tổng chi phí phát sinh loại CPTC | Tổng giá trị của các dòng chi phí phát sinh có mã loại là CPTC | Tổng chi phí phát sinh (`job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPTC').mapped('total_cost')`) |
| Tổng doanh thu dự kiến | Planned Revenue Total | `planned_revenue_total` | Tổng doanh thu dự kiến | Lấy từ doanh thu dự kiến | Tổng doanh thu dự kiến (`planned_revenue_total`) |
| Danh mục chi phí | Cost Category | `product_id.name` | Tên danh mục chi phí | Lấy từ tên sản phẩm | Danh mục chi phí (`product_id.name`) |
| ĐVT | UoM | `uom_id.name` | Đơn vị tính | Lấy từ tên đơn vị tính | ĐVT (`uom_id.name`) |
| Số lượng | Quantity | `product_qty` | Số lượng | Lấy từ số lượng sản phẩm | Số lượng (`product_qty`) |
| Đơn giá mua | Purchase Unit Price | `cost_price` | Đơn giá mua | Lấy từ đơn giá mua | Đơn giá mua (`cost_price`) |
| Giá trị mua | Purchase Value | `total_cost` | Tổng giá trị mua | Lấy từ tổng chi phí | Giá trị mua (`total_cost`) |
| Ghi chú | Note | `note` | Nội dung ghi chú | Lấy từ ghi chú | Ghi chú (`note`) |
| Danh mục vật tư | Material Category | `description` | Mô tả danh mục vật tư | Lấy từ mô tả | Danh mục vật tư (`description`) |
| Khối lượng | Quantity | `product_qty` | Khối lượng | Lấy từ số lượng sản phẩm | Khối lượng (`product_qty`) |
| Giá trị Mua / Đơn giá Mua | Purchase Value / Purchase Unit Price | `cost_price` | Đơn giá mua | Lấy từ đơn giá mua | Giá trị Mua / Đơn giá Mua (`cost_price`) |
| Giá trị Mua | Purchase Value | `total_cost` | Tổng giá trị mua | Lấy từ tổng chi phí | Giá trị Mua (`total_cost`) |
| Giá trị Bán / Đơn giá Bán | Sale Value / Sale Unit Price | `sale_price` | Đơn giá bán | Lấy từ giá bán | Giá trị Bán / Đơn giá Bán (`sale_price`) |
| Ghi chú | Note | `note` | Nội dung ghi chú | Lấy từ ghi chú | Ghi chú (`note`) |
| Tổng chi phí phát sinh (CPVH) | Total Overhead Cost (CPVH) | `sum(job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPVH').mapped('total_cost'))` | Tổng chi phí phát sinh loại CPVH | Tổng giá trị của các dòng chi phí phát sinh có mã loại là CPVH | Tổng chi phí phát sinh (`job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPVH').mapped('total_cost')`) |
| Tổng chi phí phát sinh (CPTC) | Total Overhead Cost (CPTC) | `sum(job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPTC').mapped('total_cost'))` | Tổng chi phí phát sinh loại CPTC | Tổng giá trị của các dòng chi phí phát sinh có mã loại là CPTC | Tổng chi phí phát sinh (`job_overhead_line_ids.filtered(lambda x: x.job_type_id.code == 'CPTC').mapped('total_cost')`) |
| Tổng chi phí phát sinh | Total Overhead Cost | `sum(job_overhead_line_ids.mapped('total_cost'))` | Tổng chi phí phát sinh | Tổng giá trị của tất cả các dòng chi phí phát sinh | Tổng chi phí phát sinh (`job_overhead_line_ids.mapped('total_cost')`) |
| Danh mục vật tư | Material Category | `description` | Mô tả danh mục vật tư | Lấy từ mô tả | Danh mục vật tư (`description`) |
| ĐVT | UoM | `uom_id.name` | Đơn vị tính | Lấy từ tên đơn vị tính | ĐVT (`uom_id.name`) |
| Số lượng | Quantity | `product_qty` | Số lượng | Lấy từ số lượng sản phẩm | Số lượng (`product_qty`) |
| Đơn giá mua | Purchase Unit Price | `cost_price` | Đơn giá mua | Lấy từ đơn giá mua | Đơn giá mua (`cost_price`) |
| Giá trị mua | Purchase Value | `total_cost` | Tổng giá trị mua | Lấy từ tổng chi phí | Giá trị mua (`total_cost`) |
| Ghi chú | Note | `note` | Nội dung ghi chú | Lấy từ ghi chú | Ghi chú (`note`) |
| Danh mục vật tư | Material Category | `description` | Mô tả danh mục vật tư | Lấy từ mô tả | Danh mục vật tư (`description`) |
| ĐVT | UoM | `uom_id.name` | Đơn vị tính | Lấy từ tên đơn vị tính | ĐVT (`uom_id.name`) |
| Số lượng | Quantity | `product_qty` | Số lượng | Lấy từ số lượng sản phẩm | Số lượng (`product_qty`) |
| Đơn giá mua | Purchase Unit Price | `cost_price` | Đơn giá mua | Lấy từ đơn giá mua | Đơn giá mua (`cost_price`) |
| Giá trị mua | Purchase Value | `total_cost` | Tổng giá trị mua | Lấy từ tổng chi phí | Giá trị mua (`total_cost`) |
| Ghi chú | Note | `note` | Nội dung ghi chú | Lấy từ ghi chú | Ghi chú (`note`) |
| Danh mục vật tư | Material Category | `description` | Mô tả danh mục vật tư | Lấy từ mô tả | Danh mục vật tư (`description`) |
| ĐVT | UoM | `uom_id.name` | Đơn vị tính | Lấy từ tên đơn vị tính | ĐVT (`uom_id.name`) |
| Số lượng | Quantity | `product_qty` | Số lượng | Lấy từ số lượng sản phẩm | Số lượng (`product_qty`) |
| Đơn giá mua | Purchase Unit Price | `cost_price` | Đơn giá mua | Lấy từ đơn giá mua | Đơn giá mua (`cost_price`) |
| Giá trị mua | Purchase Value | `total_cost` | Tổng giá trị mua | Lấy từ tổng chi phí | Giá trị mua (`total_cost`) |
| Ghi chú | Note | `note` | Nội dung ghi chú | Lấy từ ghi chú | Ghi chú (`note`) |
| ? | ? | `line.product_id.name` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| ? | ? | `line.uom_id.name` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| ? | ? | `line.product_qty` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| ? | ? | `line.cost_price` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| ? | ? | `line.total_cost` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| ? | ? | `line.note` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

> **Lưu ý:** Các dòng có ký hiệu [?] là do dữ liệu chưa xác định được nhãn tiếng Việt và ý nghĩa nghiệp vụ từ mã nguồn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_other_materials_jcs.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Other Materials JCS (TRADING - XLSX) được trích xuất từ chứng từ tính giá thành.

Mẫu in này được sinh ra từ các vòng lặp sau:
- Vòng lặp qua các dòng chi phí bổ sung (job_overhead_line_ids) tại hàng thân 39, 45 và 51.
- Vòng lặp qua các dòng chi phí vật tư (job_cost_line_ids) tại hàng thân 61.

Các điều kiện hiển thị và lọc dữ liệu trong mẫu:
- Dòng dữ liệu chỉ hiển thị khi loại chi phí không thuộc nhóm CPTC hoặc CPVH và không có loại hiển thị (display_type).
- Dòng dữ liệu chỉ hiển thị khi loại chi phí thuộc nhóm CPVH và không có loại hiển thị (display_type).
- Dòng dữ liệu chỉ hiển thị khi loại chi phí thuộc nhóm CPTC và không có loại hiển thị (display_type).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin chung như:
- Tên công ty (viết hoa)
- Địa chỉ công ty
- Số chứng từ
- Ngày tạo
- Tên dự án
- Hạn mức tín dụng
- Mô tả
- Tên đối tác
- Tổng nợ phải thu
- Tên đối tác (lặp lại)
- Nợ hiện tại
- Nợ quá hạn
- Thời hạn thanh toán
- Tên thời hạn thanh toán
- Tổng vật tư
- Tổng chi phí chung (không bao gồm CPTC và CPVH)
- Tổng chi phí chung (CPVH)
- Tổng chi phí chung (CPTC)
- Tổng doanh thu dự kiến

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn. Các nhóm dữ liệu bao gồm:

Nhóm chi phí chung (Job Overhead Lines):
- Danh mục chi phí
- ĐVT
- Số lượng
- Đơn giá mua
- Giá trị mua
- Ghi chú

Nhóm chi phí vật tư (Job Cost Lines):
- Danh mục vật tư
- ĐVT
- Khối lượng
- Giá trị Mua / Đơn giá Mua
- Giá trị Mua
- Giá trị Bán / Đơn giá Bán
- Ghi chú

Các dòng tính toán tổng hợp:
- Tổng khối lượng sản phẩm
- Tổng giá trị mua
- Tổng doanh thu (tính bằng tích của khối lượng và đơn giá bán)

#### Phần cuối
Báo cáo kết thúc bằng các thông tin xác nhận:
- Người ký 1
- Ngày ký 1
- Người ký 2
- Ngày ký 2
- Người ký 3
- Ngày ký 3
- Người ký 4
- Ngày ký 4

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Danh mục chi phí | - | `line.product_id.name or ''` | Cho biết danh mục chi phí. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường tên đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| Số lượng | - | `line.product_qty or 0` | Cho biết số lượng. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| Đơn giá mua | - | `line.cost_price or 0` | Cho biết đơn giá mua. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị mua | - | `line.total_cost or 0` | Cho biết giá trị mua của mặt hàng. | Lấy từ trường tổng chi phí (line.total_cost). | Giá trị mua (line.total__cost) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của mặt hàng. | Lấy từ trường ghi chú (line.note). | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên sản phẩm. | Lấy từ trường tên sản phẩm (line.product_id.name). | (cột 2) (line.product_id.name) | [Code] |
| (cột 3) | - | `line.uom_id.name or 0` | [?] | [?] | [?] | [?] |
| (cột 4) | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường product_qty của dòng dữ liệu. | Số lượng (product_qty) | [Code] |
| (cột 5) | - | `line.cost_price or 0` | Cho biết đơn giá mua của sản phẩm. | Lấy từ trường cost_price của dòng dữ liệu. | Đơn giá mua (cost_price) | [Code] |
| (cột 6) | - | `line.total_cost or 0` | Cho biết giá trị mua của sản phẩm. | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị mua (total_cost) | [Code] |
| (cột 7) | - | `line.note or ''` | Cho biết ghi chú của dòng dữ liệu. | Lấy từ trường note của dòng dữ liệu. | Ghi chú (note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết danh mục chi phí. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| (cột 3) | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường tên đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| (cột 4) | - | `line.product_qty or 0` | Cho biết số lượng. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| (cột 5) | - | `line.cost_price or 0` | Cho biết đơn giá mua. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| (cột 6) | - | `line.total_cost or 0` | Cho biết giá trị mua của dòng. | Lấy giá trị từ trường total_cost của dòng. | Giá trị mua (line.total_cost) | [Code] |
| (cột 7) | - | `line.note or ''` | Cho biết ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Cho biết danh mục vật tư của dòng. | Lấy giá trị từ trường description của dòng. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của dòng. | Lấy giá trị từ trường name của uom_id. | ĐVT (line.uom_id.name) | [Code] |
| Khối lượng | - | `line.product_qty or 0` | Cho biết khối lượng của sản phẩm. | Lấy từ trường product_qty của dòng dữ liệu. | Khối lượng (product_qty) | [Code] |
| Giá trị Mua / Đơn giá Mua | - | `line.cost_price or 0` | Cho biết đơn giá mua của sản phẩm. | Lấy từ trường cost_price của dòng dữ liệu. | Giá trị Mua / Đơn giá Mua (cost_price) | [Code] |
| Giá trị Mua | - | `line.total_cost or 0` | Cho biết giá trị mua của sản phẩm. | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị Mua (total_cost) | [Code] |
| Giá trị Bán / Đơn giá Bán | - | `line.sale_price or 0` | Cho biết đơn giá bán của sản phẩm. | Lấy từ trường sale_price của dòng dữ liệu. | Giá trị Bán / Đơn giá Bán (sale_price) | [Code] |
| Ghi chú | - | `line.note or ''` | Cột cho biết nội dung ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Danh mục chi phí | ĐVT | Số lượng | Đơn giá mua | Giá trị mua | Ghi chú | (cột 2) | (cột 3) | (cột 4) | (cột 5) | (cột 6) | (cột 7) | Danh mục vật tư | ĐVT | Khối lượng | Giá trị Mua / Đơn giá Mua | Giá trị Mua | Giá trị Bán / Đơn giá Bán | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vật tư A | Cái | 10 | 100 | 1000 | Ghi chú 1 | Vật tư A | Cái | 10 | 100 | 1000 | Ghi chú 1 | Vật tư A | Cái | 10 | 100 | 1000 | 150 | 150 |
| Vật tư B | Mét | 5 | 200 | 1000 | Ghi chú 2 | Vật tư B | Mét | 5 | 200 | 1000 | Ghi chú 2 | Vật tư B | Mét | 5 | 200 | 1000 | 300 | 300 |
| Vật tư C | Bộ | 2 | 500 | 1000 | Ghi chú 3 | Vật tư C | Bộ | 2 | 500 | 1000 | Ghi chú 3 | Vật tư C | Bộ | 2 | 500 | 1000 | 400 | 400 |

Phép tính kiểm tra:
10 (Số lượng) * 100 (Đơn giá mua) = 1000 (Giá trị mua)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Danh mục chi phí lấy từ đâu?
Lấy từ trường tên sản phẩm (product_id.name). Nguồn: Danh mục chi phí. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy từ trường tên đơn vị tính (uom_id.name). Nguồn: ĐVT. Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy từ trường số lượng sản phẩm (product_qty). Nguồn: Số lượng. Xem mục 7.

#### Cột Đơn giá mua lấy từ đâu?
Lấy từ trường đơn giá mua (cost_price). Nguồn: Đơn giá mua. Xem mục 7.

#### Cột Giá trị mua lấy từ đâu?
Lấy từ trường tổng chi phí (line.total_cost). Nguồn: Giá trị mua. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo in theo chứng từ đang chọn?
Báo cáo không sử dụng bộ lọc riêng, dữ liệu hiển thị dựa trên chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
