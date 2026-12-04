---
title: Purchase Order (.pdf)
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_purchase_report:act_report_purchase_order_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Purchase Order (.pdf)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để xác nhận đơn hàng giữa các bên liên quan. Bộ phận mua hàng sử dụng báo cáo này để gửi cho nhà cung cấp hoặc các bên liên quan dựa trên dữ liệu từ chứng từ Đơn hàng.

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
- Vòng lặp sinh ra các dòng chi tiết đơn hàng từ chứng từ được chọn.
- Các dòng con được lọc theo điều kiện hiển thị trong mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo hiển thị tên đơn hàng kèm theo mã định danh. Các hàng tiêu đề bao gồm thông tin công ty, số điện thoại, email, website và các thông tin về người đại diện, người thực hiện. Các nhóm tiêu đề gộp bao gồm:
- I. THÔNG TIN ĐẶT HÀNG: Gồm các thông tin về tên công trình, thời gian giao hàng, nơi giao hàng, thời hạn thanh toán và hồ sơ gốc.
- II. GIAO NHẬN: Gồm thông tin đại diện nhận hàng và các thông tin đại diện bên A, bên B.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng hàng hóa. Các dòng này được sắp xếp theo thứ tự chứng từ được chọn. Mỗi dòng bao gồm các cột:
- STT
- Chủng loại hàng hóa
- Số lượng
- ĐVT
- Đơn giá(chưa GTGT)
- ThuếGTGT
- Thành tiền(VND)

Báo cáo hiển thị 7 cột trong phần thân.

#### Phần cuối
Phần cuối báo cáo hiển thị các dòng tổng và thông tin bổ sung:
- Tổng chưa thuế GTGT
- Tổng cộng
- Bằng chữ
- Thông tin về dự án, ngày lập kế hoạch, điều khoản thanh toán và yêu cầu tùy chỉnh.
- Thông tin người tạo yêu cầu tùy chỉnh và người phụ trách dự án.

> **Lưu ý:** Các dòng tổng và thông tin bổ sung được hiển thị dựa trên dữ liệu của đơn hàng và các yêu cầu tùy chỉnh liên quan.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `i+1` | Số thứ tự của các dòng trong báo cáo. | Tính dựa trên vị trí dòng của báo cáo. | Số thứ tự (STT) | [Code] |
| Chủng loại hàng hóa | - | `''.join(c for c in (line.name or '') if c.isprintable())` | [?] | [?] | [?] | [?] |
| Số lượng | - | `line.product_qty or ''` | Số lượng sản phẩm được đặt mua | Lấy giá trị từ trường Số lượng trên từng dòng sản phẩm của đơn hàng mua. | Số lượng (line.product_qty) | [Code] |
| ĐVT | - | `line.product_uom.name or ''` | [?] | [?] | [?] | [?] |
| Đơn giá(chưa GTGT) | - | `line.price_unit or ''` | Giá bán của sản phẩm trên đơn hàng mua. | Lấy giá trị từ trường Đơn giá(chưa GTGT) trên từng dòng sản phẩm. | Đơn giá(chưa GTGT) (line.price_unit) | [Code] |
| ThuếGTGT | - | `"%s%s" % (data['_tools_']['formatLang'](line.taxes_id.amount, digits=0), '%' if line.taxes_id.amount_type != 'fixed' els` | Giá trị thuế GTGT của từng dòng sản phẩm | Lấy giá trị từ trường Thuế GTGT (taxes_id.amount) và định dạng với 0 chữ số thập phân. | Giá trị Thuế GTGT (taxes_id.amount) | [Code] |
| Thành tiền(VND) | - | `line.price_subtotal or ''` | Tổng giá trị của từng mặt hàng trong đơn hàng mua trước khi tính thuế. | Lấy giá trị từ trường Thành tiền của từng dòng sản phẩm. | Thành tiền(VND) (line.price_subtotal) | [Code] |
| Thành tiền(VND) | - | `subtotal['amount'] or 0` | [?] | [?] | [?] | [?] |
| STT | - | `amount_by_group['tax_group_name']` | Số thứ tự của nhóm thuế. | Lấy từ trường tax_group_name trong dữ liệu nhóm thuế. | Tên nhóm thuế (tax_group_name) | [Code] |
| Thành tiền(VND) | - | `amount_by_group['tax_group_amount'] or 0` | Tổng tiền của nhóm thuế. | Lấy từ trường tax_group_amount hoặc 0. | Tổng tiền nhóm thuế (tax_group_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Chủng loại hàng hóa | Số lượng | ĐVT | Đơn giá(chưa GTGT) | ThuếGTGT | Thành tiền(VND) | Thành tiền(VND) | STT | Thành tiền(VND) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | 10 | Cái | 100,000 | 10% | 1,000,000 | 1,000,000 | 1 | 100,000 |
| 2 | Sản phẩm B | 5 | Cái | 200,000 | 10% | 1,000,000 | 1,000,000 | 1 | 1,000,000 |

Kiểm tra phép tính:
10 * 100,000 = 1,000,000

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
Lấy giá trị từ trường Số lượng trên từng dòng sản phẩm của đơn hàng mua. Nguồn: Số lượng. Xem mục 7.

#### Cột Đơn giá(chưa GTGT) lấy từ đâu?
Lấy giá trị từ trường Đơn giá(chưa GTGT) trên từng dòng sản phẩm. Nguồn: Đơn giá(chưa GTGT). Xem mục 7.

#### Cột ThuếGTGT lấy từ đâu?
Lấy giá trị từ trường Thuế GTGT (taxes_id.amount) và định dạng với 0 chữ số thập phân. Nguồn: Giá trị Thuế GTGT. Xem mục 7.

#### Cột Thành tiền(VND) lấy từ đâu?
Lấy giá trị từ trường Thành tiền của từng dòng sản phẩm. Nguồn: Thành tiền(VND). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
