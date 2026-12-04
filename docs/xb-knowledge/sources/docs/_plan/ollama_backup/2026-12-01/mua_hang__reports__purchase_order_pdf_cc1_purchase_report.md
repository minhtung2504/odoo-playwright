---
title: Purchase Order (.pdf)
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_purchase_report:act_report_purchase_order_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Purchase Order (.pdf)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để xác nhận đơn hàng giữa hai bên dựa trên tình hình thực tế. Bộ phận mua hàng sử dụng báo cáo này để lấy dữ liệu từ các chứng từ đơn hàng đã được phê duyệt.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_purchase_order.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
- In từ chứng từ Đơn hàng.
- Vòng lặp sinh dòng từ các dòng sản phẩm trong đơn hàng.
- Các dòng con được lọc theo điều kiện hiển thị của mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo hiển thị tên đơn hàng kèm theo tên loại báo cáo. Các hàng tiêu đề bao gồm các nhóm thông tin:
- I. THÔNG TIN ĐẶT HÀNG: Gồm các thông tin về Tên công trình, Thời gian giao hàng, Nơi giao hàng, Thời hạn thanh toán và Hồ sơ gốc.
- II. GIAO NHẬN: Gồm các thông tin về Đại diện nhận hàng, ĐẠI DIỆN BÊN A và ĐẠI DIỆN BÊN B.

Các ô gộp và thông tin cố định bao gồm:
- Tên công ty (viết hoa).
- Thông tin liên hệ (Số điện thoại, Fax, Website).
- Số đơn hàng và Ngày lập đơn hàng.
- Tên công ty (viết hoa) và các thông tin về người tạo (Tên, Chức vụ, Số điện thoại, Email).
- Tên đối tác (viết hoa) và các thông tin đại diện (Đại diện, Chức vụ).

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng hàng hóa dựa trên thứ tự chứng từ được chọn. Báo cáo hiển thị 9 cột thông tin:
1. STT
2. Chủng loại hàng hóa
3. (không hiện)
4. (không hiện)
5. Số lượng
6. ĐVT
7. Đơn giá(chưa GTGT)
8. ThuếGTGT
9. Thành tiền(VND)

Báo cáo hiển thị 3 nhóm dòng tổng:
- Tổng chưa thuế GTGT: Hiển thị Thành tiền(VND) cho từng nhóm hàng.
- Tổng cộng: Hiển thị Thành tiền(VND) cho từng nhóm hàng.
- Bằng chữ: Hiển thị nội dung tổng cộng bằng chữ.

#### Phần cuối
Phần cuối báo cáo hiển thị các thông tin bổ sung và xác nhận:
- Tên công trình
- Ngày lập đơn hàng
- Địa chỉ công ty
- Điều khoản thanh toán
- Đơn yêu cầu tùy chỉnh
- Người tạo đơn yêu cầu tùy chỉnh
- Người phụ trách công trình
- Số điện thoại người phụ trách công trình
- Xác nhận đơn hàng

> **Lưu ý:** Các thông tin về người đại diện và người thực hiện được hiển thị dựa trên loại hình kinh doanh của đơn hàng. Nếu là loại hình thương mại, hệ thống hiển thị Đinh Tú Tài và Phó Tổng Giám Đốc; nếu không phải, hệ thống hiển thị Đinh Văn Hùng và GĐ CƯ&KDVT.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `i+1` | Số thứ tự của các dòng trong báo cáo. | Tính dựa trên vị trí dòng của báo cáo. | Số thứ tự (STT) | [Code] |
| Chủng loại hàng hóa | - | `''.join(c for c in (line.name or '') if c.isprintable())` | [?] | [?] | [?] | [?] |
| Số lượng | - | `line.product_qty or ''` | Số lượng sản phẩm được đặt mua trên mỗi dòng hàng. | Lấy giá trị từ trường Số lượng trên dòng hàng. | Số lượng (line.product_qty) | [Code] |
| ĐVT | - | `line.product_uom.name or ''` | [?] | [?] | [?] | [?] |
| Đơn giá(chưa GTGT) | - | `line.price_unit or ''` | Giá bán của sản phẩm tại thời điểm đặt hàng. | Lấy giá trị từ trường Đơn giá(chưa GTGT) trên từng dòng sản phẩm. | Đơn giá(chưa GTGT) (line.price_unit) | [Code] |
| ThuếGTGT | - | `"%s%s" % (data['_tools_']['formatLang'](line.taxes_id.amount, digits=0), '%' if line.taxes_id.amount_type != 'fixed' els` | Giá trị thuế GTGT | Lấy giá trị từ trường thuế GTGT (taxes_id.amount) và định dạng với 0 chữ số thập phân. | Giá trị thuế GTGT (taxes_id.amount) | [Code] |
| Thành tiền(VND) | - | `line.price_subtotal or ''` | Tổng giá trị của từng mặt hàng trong đơn hàng mua trước khi tính thuế và chiết khấu. | Lấy giá trị từ trường Thành tiền của từng dòng sản phẩm. | Thành tiền (line.price_subtotal) | [Code] |
| Thành tiền(VND) | - | `subtotal['amount'] or 0` | [?] | [?] | [?] | [?] |
| STT | - | `amount_by_group['tax_group_name']` | Số thứ tự của nhóm thuế. | Lấy từ trường tax_group_name của nhóm thuế. | Tên nhóm thuế (tax_group_name) | [Code] |
| Thành tiền(VND) | - | `amount_by_group['tax_group_amount'] or 0` | Thành tiền của nhóm thuế. | Lấy từ trường tax_group_amount của nhóm thuế hoặc 0. | Thành tiền nhóm thuế (tax_group_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo đơn hàng mua hàng hiển thị chi tiết các mặt hàng trong đơn hàng, bao gồm số lượng, đơn giá, thuế và thành tiền.

#### Cấu trúc báo cáo

Báo cáo hiển thị các dòng dữ liệu dựa trên sản phẩm và nhóm thuế. Các cột hiển thị bao gồm:



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| STT | Chủng loại hàng hóa | Số lượng | ĐVT | Đơn giá(chưa GTGT) | ThuếGTGT | Thành tiền(VND) |
|---|---|---|---|---|---|---|
| 1 | Laptop | 2 | Cái | 1000000 | 10% | 2000000 |
| 2 | Chuột | 5 | Cái | 200000 | 10% | 1000000 |

Phép tính kiểm tra: 2 * 1000000 = 2000000.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Tính dựa trên vị trí dòng của báo cáo. Nguồn: Số thứ tự (STT). Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy giá trị từ trường Số lượng trên dòng hàng. Nguồn: Số lượng. Xem mục 7.

#### Cột Đơn giá(chưa GTGT) lấy từ đâu?
Lấy giá trị từ trường Đơn giá(chưa GTGT) trên từng dòng sản phẩm. Nguồn: Đơn giá(chưa GTGT). Xem mục 7.

#### Cột ThuếGTGT lấy từ đâu?
Lấy giá trị từ trường thuế GTGT (taxes_id.amount) và định dạng với 0 chữ số thập phân. Nguồn: Giá trị thuế GTGT. Xem mục 7.

#### Cột Thành tiền(VND) lấy từ đâu?
Lấy giá trị từ trường Thành tiền của từng dòng sản phẩm. Nguồn: Thành tiền. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
