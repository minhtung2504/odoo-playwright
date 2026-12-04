---
title: Request for Quotation (.pdf)
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_purchase_report:act_report_request_for_quotation_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Request for Quotation (.pdf)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Đề nghị báo giá (.pdf) được sử dụng để yêu cầu nhà cung cấp gửi báo giá cho các sản phẩm, hàng hóa hoặc vật tư cụ thể. Bộ phận Mua hàng sử dụng báo cáo này để lấy dữ liệu từ các dòng sản phẩm và thông tin liên hệ trong Đơn mua hàng. Báo cáo tuân thủ mẫu biểu quy định của doanh nghiệp.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu mau_de_nghi_bao_gia.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
* In từ chứng từ Đơn mua hàng.
* Vòng lặp sinh dòng từ các dòng sản phẩm trong đơn hàng.
* Điều kiện hiển thị dòng nội dung dựa trên mã loại ghi chú.
* Dòng con được lọc theo điều kiện mã loại ghi chú là thông tin liên hệ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề ĐỀ NGHỊ BÁO GIÁ, các hàng tiêu đề cột và các ô gộp.

Phần thân của báo cáo bao gồm 3 nhóm dòng:
- Nhóm dòng sản phẩm: hiển thị thông tin chi tiết về chủng loại hàng hóa, đơn vị tính, barem, khối lượng, đơn giá và thành tiền.
- Nhóm dòng thuế: hiển thị tên nhóm thuế và thành tiền của nhóm thuế.
- Nhóm dòng ghi chú: hiển thị các nội dung ghi chú bổ sung.

Phần cuối của báo cáo bao gồm dòng tổng cộng và thông tin người liên hệ.

Thứ tự các dòng hiển thị dựa trên thứ tự chứng từ được chọn.

Báo cáo hiển thị 9 cột với các nhóm tiêu đề gộp.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `i + 1` | Số thứ tự của dòng sản phẩm. | Lấy giá trị từ chỉ số của vòng lặp cộng thêm 1. | Số thứ tự (i + 1) | [Code] |
| Chủng loại hàng hóa | - | `line.product_id.name or ''` | Tên của sản phẩm. | Lấy từ tên sản phẩm (product_id.name). | Chủng loại hàng hóa (product_id.name) | [Code] |
| ĐVT | - | `line.product_uom.name or ''` | Đơn vị tính của sản phẩm. | Lấy từ tên đơn vị tính (product_uom.name). | ĐVT (product_uom.name) | [Code] |
| Barem | - | `(line.product_uom_qty / line.secondary_qty) if line.secondary_qty > 0 and line.use_secondary_unit else ''` | Giá trị quy đổi đơn vị tính. | Tính bằng cách chia số lượng đơn vị tính cho số lượng phụ nếu số lượng phụ lớn hơn 0 và có sử dụng đơn vị phụ. | Barem (product_uom_qty / secondary_qty) | [Code] |
| Khối lượng | - | `line.product_qty or ''` | Cho biết khối lượng của sản phẩm. | Lấy từ trường product_qty của dòng sản phẩm. | Khối lượng (line.product_qty) | [Code] |
| Đơn giá | - | `line.price_unit or ''` | Cho biết đơn giá của sản phẩm. | Lấy từ trường price_unit của dòng sản phẩm. | Đơn giá (line.price_unit) | [Code] |
| Thành tiền | - | `line.price_subtotal or ''` | Cho biết thành tiền của sản phẩm. | Lấy từ trường price_subtotal của dòng sản phẩm. | Thành tiền (line.price_subtotal) | [Code] |
| STT | - | `tax_group['tax_group_name']` | Cho biết số thứ tự của nhóm thuế. | Lấy từ trường tax_group_name của nhóm thuế. | STT (tax_group['tax_group_name']) | [Code] |
| Thành tiền | - | `tax_group['tax_group_amount']` | Cho biết tổng tiền của từng dòng hàng hóa. | Lấy từ trường price_subtotal của dòng hàng. | Thành tiền (tax_group['tax_group_amount']) | [Code] |
| (cột 1) | - | `i + 1` | Cho biết số thứ tự của dòng ghi chú. | Tính bằng cách lấy số thứ tự trong vòng lặp cộng thêm 1. | (cột 1) (i + 1) | [Code] |
| (cột 2) | - | `line.note_type_id.name or ''` | Cho biết loại ghi chú. | Lấy từ trường name của loại ghi chú. | (cột 2) (line.note_type_id.name or '') | [Code] |
| (cột 3) | - | `line.content or ''` | Cho biết nội dung ghi chú. | Lấy từ trường content của dòng ghi chú. | (cột 3) (line.content or '') | [Code] |
| (cột 4) | - | `line.content or ''` | Nội dung của ghi chú. | Lấy từ trường nội dung của ghi chú. | Nội dung ghi chú (line.content) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Request for Quotation (.pdf) hiển thị danh sách các sản phẩm trong yêu cầu báo giá, bao gồm thông tin về chủng loại hàng hóa, đơn vị tính, đơn giá và thành tiền. Báo cáo này cho phép người dùng xem chi tiết các mặt hàng được yêu cầu kèm theo các ghi chú liên quan.

### Cấu trúc báo cáo

Báo cáo hiển thị các dòng sản phẩm và nhóm thuế dựa trên dữ liệu từ yêu cầu báo giá. Các thông tin chính bao gồm:

*   Thông tin sản phẩm: Hiển thị tên sản phẩm, đơn vị tính, khối lượng, đơn giá và thành tiền.
*   Nhóm thuế: Hiển thị số thứ tự nhóm thuế và tổng tiền của từng dòng hàng hóa.
*   Ghi chú: Hiển thị loại ghi chú và nội dung ghi chú đi kèm.

### Bảng cột



### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| STT | Chủng loại hàng hóa | ĐVT | Barem | Khối lượng | Đơn giá | Thành tiền |
|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | Cái | - | 10 | 100 | 1000 |
| 2 | Sản phẩm B | Mét | - | 5 | 200 | 1000 |

10 * 100 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị từ chỉ số của vòng lặp cộng thêm 1. Nguồn: Số thứ tự (i + 1). Xem mục 7.

#### Cột Chủng loại hàng hóa lấy từ đâu?
Lấy từ tên sản phẩm (product_id.name). Nguồn: Chủng loại hàng hóa. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy từ tên đơn vị tính (product_uom.name). Nguồn: ĐVT. Xem mục 7.

#### Cột Barem lấy từ đâu?
Tính bằng cách chia số lượng đơn vị tính cho số lượng phụ nếu số lượng phụ lớn hơn 0 và có sử dụng đơn vị phụ. Nguồn: Barem. Xem mục 7.

#### Cột Khối lượng lấy từ đâu?
Lấy từ trường product_qty của dòng sản phẩm. Nguồn: Khối lượng. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
