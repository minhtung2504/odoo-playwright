---
title: Purchase Order (.xlsx)
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_purchase_report:act_report_purchase_order_xlsx
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Purchase Order (.xlsx)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để xác nhận đơn hàng giữa các bên liên quan. Bộ phận mua hàng và các bên liên quan sử dụng báo cáo này để kiểm tra và ký xác nhận các nội dung đặt hàng. Dữ liệu được lấy từ chứng từ Đơn hàng.

### Bảng cột
| Cột | Tiêu đề | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| 1 | STT | - | `i+1` | Số thứ tự | Số thứ tự tăng dần | Số của dòng (`order_line`) |
| 2 | Chủng loại hàng hóa | - | - | Tên loại hàng hóa | Lấy từ trường tên của dòng hàng | Tên của dòng (`line.name`) |
| 5 | Số lượng | - | `product_qty` | Số lượng đặt hàng | Lấy từ trường số lượng | Số lượng của dòng (`line.product_qty`) |
| 6 | ĐVT | - | `product_uom.name` | Đơn vị tính | Lấy từ trường tên đơn vị tính | Tên đơn vị tính của dòng (`line.product_uom.name`) |
| 7 | Đơn giá(chưa GTGT) | - | `price_unit` | Đơn giá chưa thuế | Lấy từ trường đơn giá | Đơn giá của dòng (`line.price_unit`) |
| 8 | ThuếGTGT | - | `taxes_id.amount` | Số tiền thuế | Lấy từ trường số tiền thuế | Số tiền thuế của dòng (`line.taxes_id.amount`) |
| 9 | Thành tiền(VND) | - | `price_subtotal` | Tổng tiền hàng | Lấy từ trường tổng tiền hàng | Tổng tiền hàng của dòng (`line.price_subtotal`) |
| 1 | STT | - | `tax_group_name` | Tên nhóm thuế | Lấy từ trường tên nhóm thuế | Tên nhóm thuế của dòng (`amount_by_group['tax_group_name']`) |
| 9 | Thành tiền(VND) | - | `tax_group_amount` | Tổng tiền nhóm thuế | Lấy từ trường tổng tiền nhóm thuế | Tổng tiền nhóm thuế của dòng (`amount_by_group['tax_group_amount']`) |
| 9 | Thành tiền(VND) | - | `amount` | Tổng tiền phụ | Lấy từ trường số tiền | Số tiền của dòng (`subtotal['amount']`) |
| 9 | Thành tiền(VND) | - | `amount_total` | Tổng cộng | Lấy từ trường tổng cộng | Tổng cộng của đơn hàng (`data['_object_'].tax_totals['amount_total']`) |
| 37 | Tên công trình | - | `contract_project_id.name` | Tên dự án hợp đồng | Lấy từ trường tên dự án | Tên dự án hợp đồng (`data['_object_'].contract_project_id.name`) |
| 38 | Thời gian giao hàng | - | `date_planned` | Ngày dự kiến giao | Lấy từ trường ngày dự kiến | Ngày dự kiến của đơn hàng (`data['_object_'].date_planned`) |
| 39 | Nơi giao hàng | - | `contract_project_id.company_id.street` | Địa chỉ giao hàng | Lấy từ trường địa chỉ công ty của dự án | Địa chỉ của công ty dự án (`data['_object_'].contract_project_id.company_id.street`) |
| 40 | Thời hạn thanh toán | - | `payment_term_id.name` | Điều khoản thanh toán | Lấy từ trường tên điều khoản thanh toán | Tên điều khoản thanh toán (`data['_object_'].payment_term_id.name`) |
| 41 | Hồ sơ gốc | - | `custom_requisition_id.name` | Tên yêu cầu tùy chỉnh | Lấy từ trường tên yêu cầu tùy chỉnh | Tên yêu cầu tùy chỉnh (`data['_object_'].custom_requisition_id.name`) |
| 44 | Người thực hiện | - | `custom_requisition_id.create_uid.name` | Tên người tạo yêu cầu | Lấy từ trường tên người tạo yêu cầu | Tên người tạo yêu cầu tùy chỉnh (`data['_object_'].custom_requisition_id.create_uid.name`) |
| 45 | Người phụ trách | - | `contract_project_id.user_id.name` | Tên người phụ trách dự án | Lấy từ trường tên người phụ trách | Tên người phụ trách dự án (`data['_object_'].contract_project_id.user_id.name`) |

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_purchase_order.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
- In từ chứng từ Đơn hàng.
- Vòng lặp sinh dòng từ các dòng sản phẩm trong đơn hàng.
- Các dòng con được lọc theo điều kiện hiển thị của mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Purchase Order (.xlsx) được trình bày trên một trang tính duy nhất với cấu trúc gồm ba phần chính:

Phần đầu
Phần này chứa các thông tin chung về đơn hàng và thông tin các bên liên quan. Các hàng tiêu đề bao gồm:
*   XÁC NHẬN ĐƠN HÀNG
*   Căn cứ vào tình hình thực tế,
*   Người đại diện:
*   Thực hiện:
*   Người đại diện:
*   Hai bên thỏa thuận đồng ý xác lập, ký kết và thực hiện xác nhận đơn hàng với các nội dung chính như sau:

Tiếp theo là nhóm thông tin I. THÔNG TIN ĐẶT HÀNG bao gồm các trường:
*   Tên công trình:
*   Thời gian giao hàng:
*   Nơi giao hàng:
*   Thời hạn thanh toán:
*   Hồ sơ gốc:

Và nhóm thông tin II. GIAO NHẬN bao gồm:
*   Đại diện nhận hàng:
*   ĐẠI DIỆN BÊN A
*   ĐẠI DIỆN BÊN B

Phần thân
Phần này hiển thị danh sách các mặt hàng trong đơn hàng. Báo cáo hiển thị 9 cột với các nhóm tiêu đề gộp sau:
*   STT
*   Chủng loại hàng hóa
*   Số lượng
*   ĐVT
*   Đơn giá(chưa GTGT)
*   ThuếGTGT
*   Thành tiền(VND)
*   Ghi chú

Các dòng trong phần thân được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối
Phần này hiển thị các dòng tổng kết và thông tin bổ sung:
*   Tổng chưa thuế GTGT
*   Tổng cộng
*   Bằng chữ:

Các thông tin bổ sung ở cuối báo cáo bao gồm:
*   Dự án hợp đồng
*   Ngày lập kế hoạch
*   Địa chỉ đường phố
*   Điều khoản thanh toán
*   Yêu cầu tùy chỉnh
*   Người tạo yêu cầu tùy chỉnh
*   Người quản lý dự án
*   Số điện thoại người quản lý dự án

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `i+1` | Số thứ tự của đơn hàng trong báo cáo. | Tính dựa trên vị trí dòng của đơn hàng trong danh sách báo cáo. | Số thứ tự đơn hàng (STT) | [Code] |
| Chủng loại hàng hóa | - | `''.join(c for c in (line.name or '') if c.isprintable())` | [?] | [?] | [?] | [?] |
| Số lượng | - | `line.product_qty or ''` | Số lượng sản phẩm được đặt mua trong đơn hàng. | Lấy giá trị từ trường Số lượng trên từng dòng sản phẩm của đơn hàng. | Số lượng (line.product_qty) | [Code] |
| ĐVT | - | `line.product_uom.name or ''` | [?] | [?] | [?] | [?] |
| Đơn giá(chưa GTGT) | - | `line.price_unit or ''` | Giá của sản phẩm hoặc dịch vụ tại thời điểm đặt hàng trước khi tính thuế. | Lấy giá trị từ trường Đơn giá(chưa GTGT) trên từng dòng của đơn hàng. | Đơn giá(chưa GTGT) (line.price_unit) | [Code] |
| ThuếGTGT | - | `"%s%s" % (data['_tools_']['formatLang'](line.taxes_id.amount, digits=0), '%' if line.taxes_id.amount_type != 'fixed' els` | Giá trị thuế GTGT của mặt hàng | Lấy giá trị thuế từ trường taxes_id.amount với định dạng 0 chữ số thập phân. | Giá trị thuế (taxes_id.amount) | [Code] |
| Thành tiền(VND) | - | `line.price_subtotal or ''` | Tổng giá trị của các mặt hàng trong đơn hàng mua trước khi tính thuế và chi phí bổ sung. | Lấy giá trị từ trường Thành tiền của từng dòng sản phẩm. | Thành tiền(VND) (line.price_subtotal) | [Code] |
| Thành tiền(VND) | - | `subtotal['amount'] or 0` | [?] | [?] | [?] | [?] |
| STT | - | `amount_by_group['tax_group_name']` | [?] | [?] | [?] | [?] |
| Thành tiền(VND) | - | `amount_by_group['tax_group_amount'] or 0` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị danh sách các mặt hàng trong đơn hàng mua, bao gồm số lượng, đơn giá và thành tiền.



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo Purchase Order (.xlsx).

| STT | Chủng loại hàng hóa | Số lượng | ĐVT | Đơn giá(chưa GTGT) | ThuếGTGT | Thành tiền(VND) |
|---|---|---|---|---|---|---|
| 1 | Sản phẩm A | 10 | Cái | 100,000 | 10,000 | 1,000,000 |
| 2 | Sản phẩm B | 5 | Cái | 200,000 | 20,000 | 1,000,000 |

Phép tính kiểm tra: 10 * 100,000 = 1,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Tính dựa trên vị trí dòng của đơn hàng trong danh sách báo cáo. Nguồn: Số thứ tự đơn hàng (STT). Xem mục 7.

#### Cột Số lượng lấy từ đâu?
Lấy giá trị từ trường Số lượng trên từng dòng sản phẩm của đơn hàng. Nguồn: Số lượng. Xem mục 7.

#### Cột Đơn giá(chưa GTGT) lấy từ đâu?
Lấy giá trị từ trường Đơn giá(chưa GTGT) trên từng dòng của đơn hàng. Nguồn: Đơn giá(chưa GTGT). Xem mục 7.

#### Cột ThuếGTGT lấy từ đâu?
Lấy giá trị thuế từ trường taxes_id.amount với định dạng 0 chữ số thập phân. Nguồn: Giá trị thuế. Xem mục 7.

#### Cột Thành tiền(VND) lấy từ đâu?
Lấy giá trị từ trường Thành tiền của từng dòng sản phẩm. Nguồn: Thành tiền(VND). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo hiển thị dữ liệu của nhiều chứng từ?
Báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
