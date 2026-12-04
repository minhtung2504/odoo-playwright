---
title: Steel Materials JCS (TRADING - PDF)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_pms_report:act_report_steel_materials_jcs_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Steel Materials JCS (TRADING - PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Steel Materials JCS (TRADING - PDF) được sử dụng để quản lý và theo dõi danh mục vật tư, chi phí và định mức của các dự án thi công. Báo cáo này phục vụ cho bộ phận quản lý dự án và quản lý vật tư để kiểm soát số lượng thực tế so với định mức cho phép. Dữ liệu báo cáo được trích xuất từ các chứng từ chi phí và vật tư liên quan đến dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_steel_materials_jcs.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Steel Materials JCS (TRADING - PDF) được trích xuất từ dữ liệu của chứng từ tính giá thành sản xuất.

*   Báo cáo được in từ mẫu của chứng từ tính giá thành sản xuất.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên các danh mục chi phí và danh mục vật tư liên quan.
*   Các dòng dữ liệu được hiển thị dựa trên điều kiện loại chi phí và loại hiển thị của dòng.
*   Các dòng con được lọc dựa trên mã loại chi phí (không thuộc 'CPTC' và 'CPVH') và không có loại hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và ô gộp tại phần đầu để hiển thị thông tin chung của dự án và đơn vị thực hiện.

#### Phần thân
Phần thân của báo cáo hiển thị các dòng dữ liệu từ các vòng lặp sau:
- Danh mục chi phí: Hiển thị thông tin về sản phẩm, đơn vị tính, số lượng, đơn giá mua, giá trị mua và ghi chú.
- Danh mục vật tư (Hàng 60): Hiển thị danh mục vật tư, nhà máy, giá trị mua, giá trị bán và các thông số kỹ thuật liên quan đến khối lượng.
- Danh mục vật tư (Hàng 70): Hiển thị danh mục vật tư, nhà máy, Barem, chênh lệch Barem, giá trị mua, giá trị bán và các đơn vị phụ.

Thứ tự các dòng được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Danh mục chi phí | - | `line.product_id.name or ''` | Cho biết tên danh mục chi phí. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường tên đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| Số lượng | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| Đơn giá mua | - | `line.cost_price or 0` | Cho biết đơn giá mua. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị mua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của dòng. | Lấy từ trường total_cost của dòng. | Giá trị mua (line.total_cost) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của dòng. | Lấy từ trường note của dòng. | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên sản phẩm của dòng. | Lấy từ trường name của product_id. | (cột 2) (line.product_id.name) | [Code] |
| (cột 5) | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của dòng. | Lấy từ trường name của uom_id. | (cột 5) (line.uom_id.name) | [Code] |
| (cột 6) | - | `line.product_qty or 0` | Số lượng sản phẩm | Lấy từ trường product_qty của dòng dữ liệu. | Số lượng (line.product_qty) | [Code] |
| (cột 7) | - | `line.cost_price or 0` | Đơn giá mua | Lấy từ trường cost_price của dòng dữ liệu. | Đơn giá mua (line.cost_price) | [Code] |
| (cột 8) | - | `line.total_cost or 0` | Giá trị mua | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị mua (line.total_cost) | [Code] |
| (cột 9) | - | `line.note or ''` | Ghi chú | Lấy từ trường note của dòng dữ liệu. | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết danh mục chi phí. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| (cột 5) | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường tên đơn vị tính (uom_id.name). | Đơn vị tính (uom_id.name) | [Code] |
| (cột 6) | - | `line.product_qty or 0` | Cho biết số lượng. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| (cột 7) | - | `line.cost_price or 0` | Cho biết đơn giá mua. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| (cột 8) | - | `line.total_cost or 0` | Giá trị mua của vật tư. | Lấy giá trị từ trường total_cost của dòng. | Giá trị mua (line.total_cost) | [Code] |
| (cột 9) | - | `line.note or ''` | Ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Mô tả của vật tư. | Lấy giá trị từ trường description của dòng. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Đơn vị tính của vật tư. | Lấy giá trị từ trường name của uom_id. | ĐVT (line.uom_id.name) | [Code] |
| Nhà máy | - | `line.manufacturere_id.name or ''` | Cho biết tên nhà máy sản xuất. | Lấy từ trường tên nhà máy (manufacturere_id.name). | Tên nhà máy (manufacturere_id.name) | [Code] |
| Giá trị Mua / Khối lượngMua | - | `(line.product_qty - line.barem_diff_qty) or 0` | Cho biết khối lượng mua thực tế sau khi trừ đi chênh lệch Barem. | Lấy giá trị product_qty trừ đi barem_diff_qty. Nếu không có giá trị thì lấy 0. | Khối lượng mua (product_qty - barem_diff_qty) | [Code] |
| Giá trị Mua / Đơn giáMua | - | `line.cost_price or 0` | Cho biết đơn giá mua của vật tư. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị Mua / Giá trịMua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của vật tư. | Lấy từ trường tổng giá trị mua (total_cost). | Giá trị mua (total_cost) | [Code] |
| Giá trị Bán / Khối lượngBán | - | `(line.product_qty - line.barem_diff_qty) or 0` | Cho biết giá trị bán dựa trên khối lượng bán. | Lấy giá trị (line.product_qty - line.barem_diff_qty) hoặc 0. | Giá trị Bán / Khối lượngBán (product_qty) | [Code] |
| Giá trị Bán / Đơn giáBán | - | `line.sale_price or 0` | Cho biết đơn giá bán. | Lấy giá trị line.sale_price hoặc 0. | Giá trị Bán / Đơn giáBán (sale_price) | [Code] |
| Khối lượng 2 | - | `((line.product_qty - line.barem_diff_qty)/(line.product_id.product_tmpl_id._get_manufacturer_uom_conversion(line.manufac` | Cho biết khối lượng tính toán dựa trên đơn vị đo lường thứ hai. | Tính bằng công thức (line.product_qty - line.barem_diff_qty) chia cho hệ số chuyển đổi đơn vị đo lường của nhà máy. | Khối lượng 2 (product_qty, barem_diff_qty) | [Code] |
| ĐVT2 | - | `line.secondary_uom_id.name or ''` | Cho biết đơn vị đo lường thứ hai. | Lấy tên đơn vị đo lường thứ hai (secondary_uom_id.name) hoặc chuỗi trống. | ĐVT2 (secondary_uom_id.name) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của dòng. | Lấy giá trị từ trường note. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Cho biết tên danh mục vật tư. | Lấy giá trị từ trường description. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy giá trị từ trường uom_id.name. | ĐVT (line.uom_id.name) | [Code] |
| Nhà máy | - | `line.manufacturere_id.name or ''` | Cho biết tên nhà máy. | Lấy giá trị từ trường manufacturere_id.name. | Nhà máy (line.manufacturere_id.name) | [Code] |
| Barem | - | `line.brand_id.name or ''` | Cho biết tên Barem của vật tư. | Lấy từ trường brand_id.name. | Tên Barem (brand_id.name) | [Code] |
| Chênh lệchBarem | - | `line.barem_diff_qty or 0` | Cho biết số lượng chênh lệch Barem. | Lấy từ trường barem_diff_qty. | Chênh lệch Barem (barem_diff_qty) | [Code] |
| Giá trị Mua / Đơn giáMua | - | `line.cost_price or 0` | Cho biết đơn giá mua của vật tư. | Lấy từ trường cost_price. | Đơn giá Mua (cost_price) | [Code] |
| Giá trị Mua / Giá trịMua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của vật tư. | Lấy từ trường total_cost. | Giá trị Mua (total_cost) | [Code] |
| Giá trị Bán / Khối lượngBán | - | `line.product_qty or 0` | Cho biết khối lượng bán của sản phẩm. | Lấy giá trị từ trường product_qty của dòng dữ liệu. | Khối lượng bán (product_qty) | [Code] |
| Giá trị Bán / Đơn giáBán | - | `line.sale_price or 0` | Cho biết đơn giá bán của sản phẩm. | Lấy giá trị từ trường sale_price của dòng dữ liệu. | Đơn giá bán (sale_price) | [Code] |
| Khối lượng 2 | - | `line.product_secondary_qty if line.use_secondary_unit else 0` | Cho biết khối lượng tính toán dựa trên đơn vị đo lường phụ. | Lấy giá trị từ trường product_secondary_qty nếu trường use_secondary_unit có giá trị khác 0. | Khối lượng 2 (product_secondary_qty) | [Code] |
| ĐVT2 | - | `line.secondary_uom_id.name or ''` | Cho biết đơn vị đo lường phụ của sản phẩm. | Lấy giá trị từ trường secondary_uom_id.name của dòng dữ liệu. | Đơn vị đo lường phụ (secondary_uom_id.name) | [Code] |
| Ghi chú | - | `line.note or ''` | Cột cho biết nội dung ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (line.note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Danh mục chi phí | ĐVT | Số lượng | Đơn giá mua | Giá trị mua | Ghi chú | (cột 2) | (cột 5) | (cột 6) | (cột 7) | (cột 8) | (cột 9) | Danh mục vật tư | ĐVT | Nhà máy | Giá trị Mua / Khối lượngMua | Giá trị Mua / Đơn giáMua | Giá trị Mua / Giá trịMua |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thép tấm | Cái | 10 | 100 | 1000 | Giao hàng nhanh | Thép tấm | Cái | 10 | 100 | 1000 | Giao hàng nhanh | Thép tấm A1 | Cái | Nhà máy A | 10 | 100 | 1000 |
| Sắt cây | Mét | 50 | 20 | 1000 | | Sắt cây | Mét | 50 | 20 | 1000 | | Sắt cây B1 | Mét | Nhà máy B | 50 | 20 | 1000 |
| Nhôm thanh | Cây | 100 | 5 | 500 | | Nhôm thanh | Cây | 100 | 5 | 500 | | Nhôm thanh C | Cây | Nhà máy C | 100 | 5 | 500 |

10 * 100 = 1000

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
Lấy từ trường total_cost của dòng. Nguồn: Giá trị mua. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
