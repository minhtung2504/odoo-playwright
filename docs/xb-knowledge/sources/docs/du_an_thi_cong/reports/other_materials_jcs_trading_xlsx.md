---
title: Other Materials JCS (TRADING - XLSX)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_pms_report:act_report_other_materials_jcs_xlsx
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Other Materials JCS (TRADING - XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Other Materials JCS (TRADING - XLSX) được sử dụng để quản lý và theo dõi danh mục vật tư, chi phí và giá trị mua/bán trong các dự án thi công. Báo cáo này phục vụ cho bộ phận quản lý dự án và bộ phận kinh doanh để kiểm soát định mức vật tư và chi phí thực tế. Dữ liệu được trích xuất từ các chứng từ liên quan đến chi phí dự án và danh mục vật tư.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_other_materials_jcs.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Other Materials JCS (TRADING - XLSX) được trích xuất từ chứng từ tính giá thành công trình.

Mẫu in này được sinh ra từ các dòng dữ liệu sau:
*   Các dòng thuộc danh mục chi phí bổ sung được lọc theo điều kiện loại chi phí không thuộc 'CPTC' và 'CPVH' và không có loại hiển thị.
*   Các dòng thuộc danh mục chi phí bổ sung được lọc theo điều kiện loại chi phí là 'CPVH' và không có loại hiển thị.
*   Các dòng thuộc danh mục chi phí bổ sung được lọc theo điều kiện loại chi phí là 'CPTC' và không có loại hiển thị.
*   Các dòng thuộc danh mục chi phí vật tư.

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
- Tên các đối tác liên quan
- Khoản nợ hiện tại
- Khoản nợ quá hạn
- Thời hạn thanh toán
- Tên các điều khoản thanh toán
- Tổng vật tư
- Tổng chi phí chung (không bao gồm CPTC và CPVH)
- Tổng chi phí chung (chỉ bao gồm CPVH)
- Tổng chi phí chung (chỉ bao gồm CPTC)
- Tổng doanh thu dự kiến

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn. Các nhóm dữ liệu bao gồm:

Nhóm chi phí chung (hàng 39):
Bao gồm 5 cột:
- Danh mục chi phí
- ĐVT
- Số lượng
- Đơn giá mua
- Giá trị mua
- Ghi chú

Nhóm chi phí chung (hàng 45):
Bao gồm 5 cột:
- Danh mục chi phí [?]
- ĐVT [?]
- Số lượng [?]
- Đơn giá mua [?]
- Giá trị mua [?]
- Ghi chú [?]

Nhóm chi phí chung (hàng 51):
Bao gồm 5 cột:
- Danh mục chi phí [?]
- ĐVT [?]
- Số lượng [?]
- Đơn giá mua [?]
- Giá trị mua [?]
- Ghi chú [?]

Nhóm vật tư (hàng 61):
Bao gồm 7 cột:
- Danh mục vật tư
- ĐVT
- Khối lượng
- Giá trị Mua / Đơn giá Mua
- Giá trị Mua
- Giá trị Bán / Đơn giá Bán
- Ghi chú

Các dòng dữ liệu được tính toán dựa trên các biểu thức sau:
- Tổng chi phí chung (không bao gồm CPTC và CPVH): Tổng giá trị của các dòng chi phí chung có mã loại chi phí khác với 'CPTC' và 'CPVH'.
- Tổng chi phí chung (chỉ bao gồm CPVH): Tổng giá trị của các dòng chi phí chung có mã loại chi phí là 'CPVH'.
- Tổng chi phí chung (chỉ bao gồm CPTC): Tổng giá trị của các dòng chi phí chung có mã loại chi phí là 'CPTC'.
- Tổng khối lượng: Tổng khối lượng của các dòng vật tư.
- Tổng giá trị mua: Tổng giá trị của các dòng vật tư.
- Tổng doanh thu: Tổng của (Khối lượng * Đơn giá Bán) của các dòng vật tư.

#### Phần cuối
Báo cáo hiển thị các thông tin tổng hợp và chữ ký:
- Tổng chi phí chung (tổng tất cả các dòng): Tổng giá trị của tất cả các dòng chi phí chung.
- Chữ ký 1, 2, 3, 4: Hiển thị tên người ký và ngày giờ ký cho từng chữ ký.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Danh mục chi phí | - | `line.product_id.name or ''` | Cho biết danh mục chi phí của từng dòng. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của từng dòng. | Lấy từ trường tên đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| Số lượng | - | `line.product_qty or 0` | Cho biết số lượng của từng dòng. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| Đơn giá mua | - | `line.cost_price or 0` | Cho biết đơn giá mua của từng dòng. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị mua | - | `line.total_cost or 0` | Cho biết giá trị mua của mặt hàng. | Lấy từ trường tổng chi phí (line.total_cost). | Giá trị mua (line.total__cost) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của mặt hàng. | Lấy từ trường ghi chú (line.note). | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên sản phẩm. | Lấy từ trường tên sản phẩm (line.product_id.name). | (cột 2) (line.product_id.name) | [Code] |
| (cột 3) | - | `line.uom_id.name or 0` | [?] | [?] | [?] | [?] |
| (cột 4) | - | `line.product_qty or 0` | Số lượng sản phẩm | Lấy từ trường product_qty của dòng dữ liệu. | Số lượng (product_qty) | [Code] |
| (cột 5) | - | `line.cost_price or 0` | Đơn giá mua | Lấy từ trường cost_price của dòng dữ liệu. | Đơn giá mua (cost_price) | [Code] |
| (cột 6) | - | `line.total_cost or 0` | Giá trị mua | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị mua (total_cost) | [Code] |
| (cột 7) | - | `line.note or ''` | Ghi chú | Lấy từ trường note của dòng dữ liệu. | Ghi chú (note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên danh mục chi phí. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| (cột 3) | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường tên đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| (cột 4) | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| (cột 5) | - | `line.cost_price or 0` | Cho biết đơn giá mua. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| (cột 6) | - | `line.total_cost or 0` | Cho biết giá trị mua của dòng. | Lấy giá trị từ trường total_cost của dòng. | Giá trị mua (line.total_cost) | [Code] |
| (cột 7) | - | `line.note or ''` | Cho biết ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Cho biết danh mục vật tư của dòng. | Lấy giá trị từ trường description của dòng. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của dòng. | Lấy giá trị từ trường name của đơn vị tính (line.uom_id.name). | ĐVT (line.uom_id.name) | [Code] |
| Khối lượng | - | `line.product_qty or 0` | Cho biết khối lượng của sản phẩm. | Lấy từ trường product_qty của dòng dữ liệu. | Khối lượng (product_qty) | [Code] |
| Giá trị Mua / Đơn giá Mua | - | `line.cost_price or 0` | Cho biết đơn giá mua của sản phẩm. | Lấy từ trường cost_price của dòng dữ liệu. | Giá trị Mua / Đơn giá Mua (cost_price) | [Code] |
| Giá trị Mua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của sản phẩm. | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị Mua (total_cost) | [Code] |
| Giá trị Bán / Đơn giá Bán | - | `line.sale_price or 0` | Cho biết đơn giá bán của sản phẩm. | Lấy từ trường sale_price của dòng dữ liệu. | Giá trị Bán / Đơn giá Bán (sale_price) | [Code] |
| Ghi chú | - | `line.note or ''` | Cột cho biết nội dung ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị danh mục vật tư và chi phí liên quan đến các loại vật tư khác trong hoạt động thương mại.

#### Cấu trúc báo cáo

Báo cáo bao gồm các thông tin sau:

| Danh mục chi phí | ĐVT | Số lượng | Đơn giá mua | Giá trị mua | Ghi chú | (cột 2) | (cột 3) | (cột 4) | (cột 5) | (cột 6) | (cột 7) | Danh mục vật tư | ĐVT | Khối lượng | Giá trị Mua / Đơn giá Mua | Giá trị Mua | Giá trị Bán / Đơn giá Bán | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `line.product_id.name or ''` | `line.uom_id.name or ''` | `line.product_qty or 0` | `line.cost_price or 0` | `line.total_cost or 0` | `line.note or ''` | `line.product_id.name or ''` | `line.uom_id.name or 0` | `line.product_qty or 0` | `line.cost_price or 0` | `line.total_cost or 0` | `line.note or ''` | `line.product_id.name or ''` | `line.uom_id.name or ''` | `line.product_qty or 0` | `line.cost_price or 0` | `line.total_cost or 0` | `line.sale_price or 0` | `line.note or ''` |
| Cho biết danh mục chi phí của từng dòng. | Cho biết đơn vị tính của từng dòng. | Cho biết số lượng của từng dòng. | Cho biết đơn giá mua của từng dòng. | Cho biết giá trị mua của mặt hàng. | Cho biết nội dung ghi chú của mặt hàng. | Cho biết tên sản phẩm. | [?] | Số lượng sản phẩm | Đơn giá mua | Giá trị mua | Cho biết ghi chú của dòng. | Cho biết danh mục vật tư của dòng. | Cho biết đơn vị tính của dòng. | Cho biết khối lượng của sản phẩm. | Cho biết đơn giá mua của sản phẩm. | Cho biết tổng giá trị mua của sản phẩm. | Cho biết đơn giá bán của sản phẩm. | Cho biết nội dung ghi chú của dòng. |
| Danh mục chi phí (product_id.name) | ĐVT (uom_id.name) | Số lượng (product_qty) | Đơn giá mua (cost_price) | Giá trị mua (line.total__cost) | Ghi chú (line.note) | (cột 2) (line.product_id.name) | [?] | Số lượng (product_qty) | Đơn giá mua (cost_price) | Giá trị mua (total_cost) | Ghi chú (line.note) | Danh mục vật tư (line.description) | ĐVT (line.uom_id.name) | Khối lượng (product_qty) | Giá trị Mua / Đơn giá Mua (cost_price) | Giá trị Mua (total_cost) | Giá trị Bán / Đơn giá Bán (sale_price) | Ghi chú (note) |

#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| Danh mục chi phí | ĐVT | Số lượng | Đơn giá mua | Giá trị mua | Ghi chú | (cột 2) | (cột 3) | (cột 4) | (cột 5) | (cột 6) | (cột 7) | Danh mục vật tư | ĐVT | Khối lượng | Giá trị Mua / Đơn giá Mua | Giá trị Mua | Giá trị Bán / Đơn giá Bán | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vật tư A | Cái | 10 | 100 | 1000 | Ghi chú 1 | Vật tư A | - | 10 | 100 | 1000 | Ghi chú 1 | Vật tư A | Cái | 10 | 100 | 1000 | 120 | Ghi chú 2 |
| Vật tư B | Mét | 5 | 200 | 1000 | Ghi chú 3 | Vật tư B | - | 5 | 200 | 1000 | Ghi chú 3 | Vật tư B | Mét | 5 | 200 | 1000 | 250 | Ghi chú 4 |
| Vật tư C | Bộ | 2 | 500 | 1000 | Ghi chú 5 | Vật tư C | - | 2 | 500 | 1000 | Ghi chú 5 | Vật tư C | Bộ | 2 | 500 | 1000 | 600 | Ghi chú 6 |

Phép tính kiểm tra: 10 * 100 = 1000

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

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
