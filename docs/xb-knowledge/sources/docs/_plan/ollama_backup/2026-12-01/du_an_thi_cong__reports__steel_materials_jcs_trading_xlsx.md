---
title: Steel Materials JCS (TRADING - XLSX)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_pms_report:act_report_steel_materials_jcs_xlsx
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Steel Materials JCS (TRADING - XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Steel Materials JCS (TRADING - XLSX) được sử dụng để quản lý và theo dõi danh mục vật tư, chi phí và định mức vật tư trong các dự án thi công. Báo cáo dành cho bộ phận quản lý dự án và quản lý vật tư, lấy dữ liệu từ các chứng từ chi phí và định mức vật tư của dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_steel_materials_jcs.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Steel Materials JCS (TRADING - XLSX) được trích xuất từ dữ liệu của mẫu báo cáo liên quan đến việc tính toán chi phí và vật tư.

*   Báo cáo được trích xuất từ mẫu báo cáo liên quan đến dữ liệu của mẫu báo cáo.
*   Mỗi mẫu báo cáo được chọn ra các dòng dữ liệu dựa trên các vòng lặp qua danh mục chi phí và danh mục vật tư.
*   Các dòng dữ liệu được hiển thị dựa trên điều kiện loại trừ các dòng không thuộc loại chi phí trực tiếp hoặc chi phí vận hành và không có loại hiển thị.
*   Các dòng con được lọc dựa trên điều kiện loại bỏ các dòng không thuộc loại chi phí trực tiếp hoặc chi phí vận hành và không có loại hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Steel Materials JCS (TRADING - XLSX) được cấu trúc với các phần chính như sau:

Phần đầu
Bao gồm các hàng tiêu đề và các ô gộp thông tin chung của dự án và đối tác. Các thông tin hiển thị bao gồm:
*   Tên công ty (viết hoa).
*   Địa chỉ công ty.
*   Số hiệu chứng từ và ngày tạo.
*   Tên dự án, hạn mức tín dụng và mô tả.
*   Tên đối tác, nợ hiện tại và nợ quá hạn.
*   Điều khoản thanh toán.
*   Tổng vật tư và các giá trị tổng hợp từ các dòng chi phí bổ sung (Job Overhead).

Phần thân
Phần này hiển thị danh sách các dòng chi phí và vật tư, được chia thành các nhóm sau:

1.  Danh mục chi phí: Hiển thị các dòng từ `job_overhead_line_ids`. Các cột bao gồm: Danh mục chi phí, ĐVT, Số lượng, Đơn giá mua, Giá trị mua và Ghi chú.
2.  Danh mục vật tư (Nhóm 1): Hiển thị các dòng từ `job_cost_line_ids`. Các cột bao gồm: Danh mục vật tư, ĐVT, Nhà máy, Giá trị Mua / Khối lượngMua, Giá trị Mua / Đơn giáMua, Giá trị Mua / Giá trịMua, Giá trị Bán / Khối lượngBán, Giá trị Bán / Đơn giáBán, Khối lượng 2, ĐVT2 và Ghi chú.
3.  Danh mục vật tư (Nhóm 2): Hiển thị các dòng từ `job_cost_line_ids`. Các cột bao gồm: Danh mục vật tư, ĐVT, Nhà máy, Barem, Chênh lệchBarem, Giá trị Mua / Đơn giáMua, Giá trị Mua / Giá trịMua, Giá trị Bán / Khối lượngBản, Giá trị Bán / Đơn giáBản, Khối lượng 2, ĐVT2 và Ghi chú.
4.  Danh mục vật tư (Nhóm 3): Hiển thị các dòng từ `job_overhead_line_ids`. Các cột bao gồm: Danh mục chi phí, ĐVT, Số lượng, Đơn giá mua và Giá trị mua.

Phần cuối
Bao gồm các dòng tổng kết:
*   Tổng giá trị mua của các dòng chi phí bổ sung (không bao gồm CPTC và CPVH).
*   Tổng giá trị mua của các dòng chi phí bổ sung loại CPVH.
*   Tổng giá trị mua của các dòng chi phí bổ sung loại CPTC.
*   Tổng doanh thu dự kiến.
*   Tổng giá trị mua của các dòng chi phí bổ sung (không bao gồm CPTC và CPVH) tại vị trí cuối cùng của báo cáo.

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Danh mục chi phí | - | `line.product_id.name or ''` | Cho biết tên danh mục chi phí. | Lấy từ trường sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| Số lượng | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| Đơn giá mua | - | `line.cost_price or 0` | Cho biết đơn giá mua. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị mua | - | `line.total_cost or 0` | Cho biết giá trị mua của mặt hàng. | Lấy giá trị từ trường total_cost của dòng. | Giá trị mua (line.total_cost) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên sản phẩm của dòng. | Lấy giá trị từ trường product_id.name của dòng. | (cột 2) (line.product_id.name) | [Code] |
| (cột 5) | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của dòng. | Lấy giá trị từ trường uom_id.name của dòng. | (cột 5) (line.uom_id.name) | [Code] |
| (cột 6) | - | `line.product_qty or 0` | Số lượng sản phẩm. | Lấy giá trị từ trường product_qty của dòng. | Số lượng (product_qty) | [Code] |
| (cột 7) | - | `line.cost_price or 0` | Đơn giá mua. | Lấy giá trị từ trường cost_price của dòng. | Đơn giá mua (cost_price) | [Code] |
| (cột 8) | - | `line.total_cost or 0` | Giá trị mua. | Lấy giá trị từ trường total_cost của dòng. | Giá trị mua (total_cost) | [Code] |
| (cột 9) | - | `line.note or ''` | Ghi chú. | Lấy giá trị từ trường note của dòng. | Ghi chú (note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Danh mục chi phí | Lấy từ tên sản phẩm của dòng chi phí chung. | Danh mục chi phí (product_id.name) | [Code] |
| (cột 5) | - | `line.uom_id.name or ''` | Đơn vị tính | Lấy từ tên đơn vị tính của dòng chi phí chung. | Đơn vị tính (uom_id.name) | [Code] |
| (cột 6) | - | `line.product_qty or 0` | Số lượng | Lấy từ số lượng sản phẩm của dòng chi phí chung. | Số lượng (product_qty) | [Code] |
| (cột 7) | - | `line.cost_price or 0` | Đơn giá mua | Lấy từ đơn giá mua của dòng chi phí chung. | Đơn giá mua (cost_price) | [Code] |
| (cột 8) | - | `line.total_cost or 0` | Giá trị mua của vật tư. | Lấy giá trị từ trường total_cost của dòng. | Giá trị mua (line.total_cost) | [Code] |
| (cột 9) | - | `line.note or ''` | Ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Mô tả của vật tư. | Lấy giá trị từ trường description của dòng. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | [?] | [?] | [?] | [?] |
| Nhà máy | - | `line.manufacturere_id.name or ''` | Cho biết tên nhà máy sản xuất. | Lấy từ trường tên nhà máy (manufacturere_id.name). | Tên nhà máy (manufacturere_id.name) | [Code] |
| Giá trị Mua / Khối lượngMua | - | `(line.product_qty - line.barem_diff_qty) or 0` | Cho biết khối lượng mua thực tế sau khi trừ đi chênh lệch Barem. | Tính bằng cách lấy sản lượng (product_qty) trừ đi chênh lệch Barem (barem_diff_qty). | Khối lượng mua (product_qty - barem_diff_qty) | [Code] |
| Giá trị Mua / Đơn giáMua | - | `line.cost_price or 0` | Cho biết đơn giá mua của vật tư. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị Mua / Giá trịMua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của vật tư. | Lấy từ trường tổng giá trị mua (total_cost). | Giá trị mua (total__cost) | [Code] |
| Giá trị Bán / Khối lượngBán | - | `(line.product_qty - line.barem_diff_qty) or 0` | Cho biết giá trị bán dựa trên khối lượng bán. | Lấy giá trị (line.product_qty - line.barem_diff_qty) hoặc 0. | Giá trị Bán / Khối lượngBán (product_qty) | [Code] |
| Giá trị Bán / Đơn giáBán | - | `line.sale_price or 0` | Cho biết đơn giá bán. | Lấy giá trị sale_price hoặc 0. | Giá trị Bán / Đơn giáBán (sale_price) | [Code] |
| Khối lượng 2 | - | `((line.product_qty - line.barem_diff_qty)/(line.product_id.product_tmpl_id._get_manufacturer_uom_conversion(line.manufac` | Cho biết khối lượng tính toán theo đơn vị đo lường thứ hai. | Tính bằng cách lấy (line.product_qty - line.barem_diff_qty) chia cho hệ số chuyển đổi đơn vị sản xuất của sản phẩm. | Khối lượng 2 (product_qty, barem_diff_qty) | [Code] |
| ĐVT2 | - | `line.secondary_uom_id.name or ''` | Cho biết đơn vị đo lường thứ hai. | Lấy tên đơn vị đo lường thứ hai (secondary_uom_id.name) hoặc chuỗi rỗng. | ĐVT2 (secondary_uom_id.name) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của dòng. | Lấy từ trường note của dòng. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Cho biết danh mục vật tư của dòng. | Lấy từ trường description của dòng. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của dòng. | Lấy từ trường uom_id.name của dòng. | ĐVT (line.uom_id.name) | [Code] |
| Nhà máy | - | `line.manufacturere_id.name or ''` | Cho biết nhà máy của dòng. | Lấy từ trường manufacturere_id.name của dòng. | Nhà máy (line.manufacturere_id.name) | [Code] |
| Barem | - | `line.brand_id.name or ''` | Cho biết tên Barem của vật tư. | Lấy từ trường Brand (brand_id.name). | Tên Barem (brand_id.name) | [Code] |
| Chênh lệchBarem | - | `line.barem_diff_qty or 0` | Cho biết số lượng chênh lệch Barem. | Lấy từ trường Barem Diff Qty (barem_diff_qty). | Chênh lệch Barem (barem_diff_qty) | [Code] |
| Giá trị Mua / Đơn giáMua | - | `line.cost_price or 0` | Cho biết đơn giá mua của vật tư. | Lấy từ trường Cost Price (cost_price). | Đơn giá Mua (cost_price) | [Code] |
| Giá trị Mua / Giá trịMua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của vật tư. | Lấy từ trường Total Cost (total_cost). | Giá trị Mua (total_cost) | [Code] |
| Giá trị Bán / Khối lượngBán | - | `line.product_qty or 0` | Cho biết giá trị bán dựa trên khối lượng bán. | Lấy giá trị từ trường product_qty. | Giá trị Bán / Khối lượngBán (product_qty) | [Code] |
| Giá trị Bán / Đơn giáBán | - | `line.sale_price or 0` | Cho biết giá trị bán dựa trên đơn giá bán. | Lấy giá trị từ trường sale_price. | Giá trị Bán / Đơn giáBán (sale_price) | [Code] |
| Khối lượng 2 | - | `line.product_secondary_qty if line.use_secondary_unit else 0` | Cho biết khối lượng tính theo đơn vị đo lường thứ hai. | Lấy giá trị từ trường product_secondary_qty nếu trường use_secondary_unit khác trống. | Khối lượng 2 (product_secondary_qty) | [Code] |
| ĐVT2 | - | `line.secondary_uom_id.name or ''` | Cho biết đơn vị đo lường thứ hai. | Lấy giá trị từ trường secondary_uom_id.name. | ĐVT2 (secondary_uom_id.name) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của dòng. | Lấy từ trường note của dòng. | Ghi chú (line.note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Danh mục chi phí | ĐVT | Số lượng | Đơn giá mua | Giá trị mua | Ghi chú | (cột 2) | (cột 5) | (cột 6) | (cột 7) | (cột 8) | (cột 9) | Danh mục vật tư | ĐVT | Nhà máy | Giá trị Mua / Khối lượngMua | Giá trị Mua / Đơn giáMua | Giá trị Mua / Giá trịMua |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vật tư A | Cái | 10 | 100 | 1000 | Ghi chú 1 | Vật tư A | Cái | 10 | 100 | 1000 | Ghi chú 1 | Thép tấm | Cái | Nhà máy X | 10 | 100 | 1000 |
| Vật tư B | Mét | 5 | 200 | 1000 | Ghi chú 2 | Vật tư B | Mét | 5 | 200 | 1000 | Ghi chú 2 | Thép cuộn | Mét | Nhà máy Y | 5 | 200 | 1000 |
| Vật tư C | Kg | 20 | 50 | 1000 | Ghi chú 3 | Vật tư C | Kg | 20 | 50 | 1000 | Ghi chú 3 | Thép thanh | Kg | Nhà máy Z | 20 | 50 | 1000 |

Kiểm tra phép tính:
1000 (Giá trị mua) = 10 (Số lượng) * 100 (Đơn giá mua)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Danh mục chi phí lấy từ đâu?
Lấy từ trường sản phẩm (product_id.name). Nguồn: Danh mục chi phí. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy từ trường đơn vị tính (uom_id.name). Nguồn: ĐVT. Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy từ trường số lượng sản phẩm (product_qty). Nguồn: Số lượng. Xem mục 7.

#### Cột Đơn giá mua lấy từ đâu?
Lấy từ trường đơn giá mua (cost_price). Nguồn: Đơn giá mua. Xem mục 7.

#### Cột Giá trị mua lấy từ đâu?
Lấy giá trị từ trường total_cost của dòng. Nguồn: Giá trị mua. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
