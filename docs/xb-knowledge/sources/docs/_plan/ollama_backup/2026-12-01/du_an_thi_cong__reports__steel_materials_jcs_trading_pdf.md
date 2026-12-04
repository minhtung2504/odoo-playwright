---
title: Steel Materials JCS (TRADING - PDF)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_pms_report:act_report_steel_materials_jcs_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Steel Materials JCS (TRADING - PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Steel Materials JCS (TRADING - PDF) được sử dụng để quản lý và theo dõi danh mục vật tư, chi phí và khối lượng vật tư trong các dự án thi công. Báo cáo này phục vụ cho bộ phận quản lý dự án và quản lý vật tư để kiểm soát định mức và giá trị mua/bán. Dữ liệu được trích xuất từ các chứng từ tính toán chi phí và danh mục vật tư của dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_steel_materials_jcs.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Steel Materials JCS (TRADING - PDF) được trích xuất từ dữ liệu của chứng từ tính giá thành.

*   Báo cáo được in từ mẫu của chứng từ tính giá thành.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên các danh mục chi phí và danh mục vật tư liên quan.
*   Các dòng con trong báo cáo được lọc dựa trên mã loại chi phí và thuộc tính hiển thị của dòng.
*   Báo cáo không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Steel Materials JCS (TRADING - PDF)

#### Phần đầu
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột, các ô gộp.

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn. Các dòng dữ liệu bao gồm:
- Danh mục chi phí
- Danh mục vật tư
- Các dòng chi phí chung và chi phí trực tiếp

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Danh mục chi phí | - | `line.product_id.name or ''` | Cho biết tên sản phẩm hoặc danh mục chi phí. | Lấy từ trường tên sản phẩm (product_id.name). | Tên sản phẩm (product_id.name) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của sản phẩm. | Lấy từ trường tên đơn vị tính (uom_id.name). | Đơn vị tính (uom_id.name) | [Code] |
| Số lượng | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng sản phẩm (product_qty) | [Code] |
| Đơn giá mua | - | `line.cost_price or 0` | Cho biết đơn giá mua của sản phẩm. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị mua | - | `line.total_cost or 0` | Cho biết giá trị mua của mặt hàng. | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị mua (line.total_cost) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của dòng dữ liệu. | Lấy từ trường note của dòng dữ liệu. | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên sản phẩm. | Lấy từ trường product_id.name của dòng dữ liệu. | (cột 2) (line.product_id.name) | [Code] |
| (cột 5) | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường uom_id.name của dòng dữ liệu. | (cột 5) (line.uom_id.name) | [Code] |
| (cột 6) | - | `line.product_qty or 0` | Số lượng sản phẩm | Lấy giá trị từ trường product_qty của dòng dữ liệu. | Số lượng (line.product_qty) | [Code] |
| (cột 7) | - | `line.cost_price or 0` | Đơn giá mua | Lấy giá trị từ trường cost_price của dòng dữ liệu. | Đơn giá mua (line.cost_price) | [Code] |
| (cột 8) | - | `line.total_cost or 0` | Giá trị mua | Lấy giá trị từ trường total_cost của dòng dữ liệu. | Giá trị mua (line.total_cost) | [Code] |
| (cột 9) | - | `line.note or ''` | Ghi chú | Lấy giá trị từ trường note của dòng dữ liệu. | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên sản phẩm hoặc danh mục vật tư. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục vật tư (product_id.name) | [Code] |
| (cột 5) | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của sản phẩm. | Lấy từ trường tên đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| (cột 6) | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| (cột 7) | - | `line.cost_price or 0` | Cho biết đơn giá mua của sản phẩm. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| (cột 8) | - | `line.total_cost or 0` | Giá trị mua của vật tư. | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị mua (line.total_cost) | [Code] |
| (cột 9) | - | `line.note or ''` | Ghi chú của dòng dữ liệu. | Lấy từ trường note của dòng dữ liệu. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Mô tả của vật tư. | Lấy từ trường description của dòng dữ liệu. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Đơn vị tính của vật tư. | Lấy từ trường name của đơn vị tính (uom_id.name). | ĐVT (line.uom_id.name) | [Code] |
| Nhà máy | - | `line.manufacturere_id.name or ''` | Cho biết tên nhà máy sản xuất. | Lấy từ trường tên nhà máy (manufacturere_id.name). | Tên nhà máy (manufacturere_id.name) | [Code] |
| Giá trị Mua / Khối lượngMua | - | `(line.product_qty - line.barem_diff_qty) or 0` | Cho biết khối lượng mua thực tế sau khi trừ đi chênh lệch Barem. | Tính bằng cách lấy sản lượng (product_qty) trừ đi chênh lệch Barem (barem_diff_qty). | Khối lượng mua (product_qty - barem_diff_qty) | [Code] |
| Giá trị Mua / Đơn giáMua | - | `line.cost_price or 0` | Cho biết đơn giá mua của vật tư. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị Mua / Giá trịMua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của vật tư. | Lấy từ trường tổng giá trị mua (total_cost). | Giá trị mua (total_cost) | [Code] |
| Giá trị Bán / Khối lượngBán | - | `(line.product_qty - line.barem_diff_qty) or 0` | Cho biết giá trị bán dựa trên khối lượng bán. | Lấy giá trị (line.product_qty - line.barem_diff_qty) hoặc 0. | Giá trị Bán / Khối lượngBán (product_qty) | [Code] |
| Giá trị Bán / Đơn giáBán | - | `line.sale_price or 0` | Cho biết đơn giá bán. | Lấy giá trị line.sale_price hoặc 0. | Giá trị Bán / Đơn giáBán (sale_price) | [Code] |
| Khối lượng 2 | - | `((line.product_qty - line.barem_diff_qty)/(line.product_id.product_tmpl_id._get_manufacturer_uom_conversion(line.manufac` | Cho biết khối lượng tính toán dựa trên đơn vị đo lường thứ hai. | Tính bằng công thức (line.product_qty - line.barem_diff_qty) chia cho hệ số chuyển đổi đơn vị đo lường của nhà máy. | Khối lượng 2 (product_qty, barem_diff_qty) | [Code] |
| ĐVT2 | - | `line.secondary_uom_id.name or ''` | Cho biết đơn vị đo lường thứ hai. | Lấy tên đơn vị đo lường thứ hai (secondary_uom_id.name) hoặc chuỗi rỗng. | ĐVT2 (secondary_uom_id.name) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của dòng. | Lấy giá trị từ trường note. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Cho biết tên danh mục vật tư. | Lấy giá trị từ trường description. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy giá trị từ trường uom_id.name. | ĐVT (line.uom_id.name) | [Code] |
| Nhà máy | - | `line.manufacturere_id.name or ''` | Cho biết tên nhà máy. | Lấy giá trị từ trường manufacturere_id.name. | Nhà máy (line.manufacturere_id.name) | [Code] |
| Barem | - | `line.brand_id.name or ''` | Cho biết tên Barem của vật tư. | Lấy từ trường brand_id.name của dòng dữ liệu. | Tên Barem (brand_id.name) | [Code] |
| Chênh lệchBarem | - | `line.barem_diff_qty or 0` | Cho biết số lượng chênh lệch Barem. | Lấy từ trường barem_diff_qty của dòng dữ liệu. | Chênh lệch Barem (barem_diff_qty) | [Code] |
| Giá trị Mua / Đơn giáMua | - | `line.cost_price or 0` | Cho biết đơn giá mua của vật tư. | Lấy từ trường cost_price của dòng dữ liệu. | Đơn giá Mua (cost_price) | [Code] |
| Giá trị Mua / Giá trịMua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của vật tư. | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị Mua (total_cost) | [Code] |
| Giá trị Bán / Khối lượngBán | - | `line.product_qty or 0` | Cho biết giá trị bán của sản phẩm. | Lấy giá trị từ trường product_qty. | Giá trị Bán / Khối lượngBán (product_qty) | [Code] |
| Giá trị Bán / Đơn giáBán | - | `line.sale_price or 0` | Cho biết đơn giá bán của sản phẩm. | Lấy giá trị từ trường sale_price. | Giá trị Bán / Đơn giáBán (sale_price) | [Code] |
| Khối lượng 2 | - | `line.product_secondary_qty if line.use_secondary_unit else 0` | Cho biết khối lượng của sản phẩm ở đơn vị đo lường thứ hai. | Lấy giá trị từ trường product_secondary_qty nếu trường use_secondary_unit khác trống. | Khối lượng 2 (product_secondary_qty) | [Code] |
| ĐVT2 | - | `line.secondary_uom_id.name or ''` | Cho biết đơn vị đo lường thứ hai của sản phẩm. | Lấy giá trị từ trường secondary_uom_id.name. | ĐVT2 (secondary_uom_id.name) | [Code] |
| Ghi chú | - | `line.note or ''` | Cột cho biết nội dung ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (line.note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Danh mục chi phí | ĐVT | Số lượng | Đơn giá mua | Giá trị mua | Ghi chú |
|---|---|---|---|---|---|
| Thép tấm | Cái | 10 | 100 | 1000 | Nhập kho |
| Sắt cây | Cây | 5 | 200 | 1000 | Giao hàng |
| Bulong | Bộ | 100 | 5 | 500 | |

Phép tính kiểm tra:
10 (Số lượng) * 100 (Đơn giá mua) = 1000 (Giá trị mua)
5 (Số lượng) * 200 (Đơn giá mua) = 1000 (Giá trị mua)
100 (Số lượng) * 5 (Đơn giá mua) = 500 (Giá trị mua)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Danh mục chi phí lấy từ đâu?
Lấy từ trường tên sản phẩm (product_id.name). Nguồn: Tên sản phẩm. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy từ trường tên đơn vị tính (uom_id.name). Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy từ trường số lượng sản phẩm (product_qty). Nguồn: Số lượng sản phẩm. Xem mục 7.

#### Cột Đơn giá mua lấy từ đâu?
Lấy từ trường đơn giá mua (cost_price). Nguồn: Đơn giá mua. Xem mục 7.

#### Cột Giá trị mua lấy từ đâu?
Lấy từ trường total_cost của dòng dữ liệu. Nguồn: Giá trị mua. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
