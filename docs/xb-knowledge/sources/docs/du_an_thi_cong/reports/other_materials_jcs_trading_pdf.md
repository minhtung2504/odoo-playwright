---
title: Other Materials JCS (TRADING - PDF)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_pms_report:act_report_other_materials_jcs_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Other Materials JCS (TRADING - PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Other Materials JCS (TRADING - PDF) được sử dụng để tổng hợp và quản lý danh mục vật tư, chi phí liên quan đến các dự án thi công. Báo cáo này phục vụ cho bộ phận quản lý dự án và quản lý vật tư để theo dõi số lượng, đơn giá và giá trị mua của các loại vật tư từ chứng từ tính giá dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_other_materials_jcs.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ thuộc loại Chi phí công việc.

- Hệ thống duyệt qua danh sách các dòng chi phí chung (`job_overhead_line_ids`) và các dòng chi phí vật tư (`job_cost_line_ids`) của chứng từ được chọn.
- Các dòng con trong danh mục chi phí được lọc và hiển thị dựa trên mã loại chi phí (`job_type_id.code`).
- Các dòng con trong danh mục vật tư được lọc dựa trên mã loại chi phí (`job_type_id.code`).
- Các điều kiện `if` trong mẫu in dùng để ẩn hoặc hiện các dòng dựa trên thuộc tính `display_type` và mã loại chi phí.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị tiêu đề dựa trên tên của đối tượng, định dạng là `[Tên đối tượng] Other Materials`. Các hàng tiêu đề bao gồm thông tin về công ty, dự án, hạn mức tín dụng, đối tác và các thông tin định danh khác.

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu từ các danh sách liên quan đến chi phí và vật tư của công việc. Các dòng được sắp xếp theo thứ tự chứng từ được chọn.

Báo cáo bao gồm các nhóm dữ liệu sau:
- Danh mục chi phí: Hiển thị thông tin từ danh sách chi phí chung của công việc bao gồm Danh mục chi phí, ĐVT, Số lượng, Đơn giá mua, Giá trị mua và Ghi chú.
- Danh mục vật tư: Hiển thị thông tin từ danh sách chi phí vật tư bao gồm Danh mục vật tư, ĐVT, Khối lượng, Giá trị Mua / Đơn giá Mua, Giá trị Mua, Giá trị Bán / Đơn giá Bán và Ghi chú.
- Các dòng bổ sung: Các dòng dữ liệu khác từ danh sách chi phí chung của công việc được hiển thị tại các vị trí tương ứng trong mẫu.

#### Phần cuối
Báo cáo hiển thị các dòng tổng hợp về tổng số lượng, tổng giá trị mua và tổng doanh thu dự kiến. Cuối báo cáo là các thông tin về chữ ký và ngày ký của các bên liên quan.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Danh mục chi phí | - | `line.product_id.name or ''` | Cho biết tên danh mục chi phí. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường tên đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| Số lượng | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| Đơn giá mua | - | `line.cost_price or 0` | Cho biết đơn giá mua của sản phẩm. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| Giá trị mua | - | `line.total_cost or 0` | Cho biết giá trị mua của mặt hàng. | Lấy từ trường tổng chi phí (line.total_cost). | Giá trị mua (line.total_cost) | [Code] |
| Ghi chú | - | `line.note or ''` | Cho biết nội dung ghi chú của mặt hàng. | Lấy từ trường ghi chú (line.note). | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên sản phẩm. | Lấy từ trường tên sản phẩm (line.product_id.name). | (cột 2) (line.product_id.name) | [Code] |
| (cột 3) | - | `line.uom_id.name or 0` | [?] | [?] | [?] | [?] |
| (cột 4) | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường product_qty của dòng dữ liệu. | Số lượng (product_qty) | [Code] |
| (cột 5) | - | `line.cost_price or 0` | Cho biết đơn giá mua của sản phẩm. | Lấy từ trường cost_price của dòng dữ liệu. | Đơn giá mua (cost_price) | [Code] |
| (cột 6) | - | `line.total_cost or 0` | Cho biết giá trị mua của sản phẩm. | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị mua (total_cost) | [Code] |
| (cột 7) | - | `line.note or ''` | Nội dung ghi chú của từng dòng chi phí. | Lấy giá trị từ trường Ghi chú của dòng chi phí. | Ghi chú (line.note) | [Code] |
| (cột 2) | - | `line.product_id.name or ''` | Cho biết tên danh mục chi phí. | Lấy từ trường tên sản phẩm (product_id.name). | Danh mục chi phí (product_id.name) | [Code] |
| (cột 3) | - | `line.uom_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường tên đơn vị tính (uom_id.name). | ĐVT (uom_id.name) | [Code] |
| (cột 4) | - | `line.product_qty or 0` | Cho biết số lượng sản phẩm. | Lấy từ trường số lượng sản phẩm (product_qty). | Số lượng (product_qty) | [Code] |
| (cột 5) | - | `line.cost_price or 0` | Cho biết đơn giá mua. | Lấy từ trường đơn giá mua (cost_price). | Đơn giá mua (cost_price) | [Code] |
| (cột 6) | - | `line.total_cost or 0` | Cho biết giá trị mua của dòng. | Lấy giá trị từ trường total_cost của dòng. | Giá trị mua (line.total_cost) | [Code] |
| (cột 7) | - | `line.note or ''` | Cho biết ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (line.note) | [Code] |
| Danh mục vật tư | - | `line.description or ''` | Cho biết danh mục vật tư của dòng. | Lấy giá trị từ trường description của dòng. | Danh mục vật tư (line.description) | [Code] |
| ĐVT | - | `line.uom_id.name or ''` | Cho biết đơn vị tính của dòng. | Lấy giá trị từ trường name của uom_id. | ĐVT (line.uom_id.name) | [Code] |
| Khối lượng | - | `line.product_qty or 0` | Cho biết khối lượng của sản phẩm. | Lấy từ trường product_qty của dòng dữ liệu. | Khối lượng (product_qty) | [Code] |
| Giá trị Mua / Đơn giá Mua | - | `line.cost_price or 0` | Cho biết đơn giá mua của sản phẩm. | Lấy từ trường cost_price của dòng dữ liệu. | Giá trị Mua / Đơn giá Mua (cost_price) | [Code] |
| Giá trị Mua | - | `line.total_cost or 0` | Cho biết tổng giá trị mua của sản phẩm. | Lấy từ trường total_cost của dòng dữ liệu. | Giá trị Mua (total_cost) | [Code] |
| Giá trị Bán / Đơn giá Bán | - | `line.sale_price or 0` | Cho biết đơn giá bán của sản phẩm. | Lấy từ trường sale_price của dòng dữ liệu. | Giá trị Bán / Đơn giá Bán (sale_price) | [Code] |
| Ghi chú | - | `line.note or ''` | Cột cho biết nội dung ghi chú của dòng. | Lấy giá trị từ trường note của dòng. | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị danh mục vật tư và các thông tin liên quan đến giá trị mua, giá trị bán của các loại vật tư trong dự án.

#### Cấu trúc báo cáo
Báo cáo bao gồm các cột sau:



#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Danh mục chi phí | ĐVT | Số lượng | Đơn giá mua | Giá trị mua | Ghi chú |
|---|---|---|---|---|---|
| Xi măng | Cái | 100 | 50,000 | 5,000,000 | Loại A |
| Thép | Cây | 50 | 200,000 | 10,000,000 | Loại B |
| Gạch | Viên | 1000 | 5,000 | 5,000,000 | Loại C |

Kiểm tra phép tính: 100 * 50,000 = 5,000,000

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
