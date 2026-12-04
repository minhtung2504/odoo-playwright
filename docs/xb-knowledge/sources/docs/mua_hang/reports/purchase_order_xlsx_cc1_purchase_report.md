---
title: Purchase Order (.xlsx)
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: cc1_purchase_report:act_report_purchase_order_xlsx
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Purchase Order (.xlsx)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để xác nhận đơn hàng giữa các bên liên quan. Bộ phận mua hàng sử dụng báo cáo này để trích xuất dữ liệu từ các chứng từ Đơn hàng mua.

### Bảng cột

| Cột | Tiêu đề | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| 1 | STT | - | `i+1` | Số thứ tự | Số thứ tự tăng dần | Số của dòng (`order_line`) |
| 2 | Chủng loại hàng hóa | - | `line.name` | Tên loại hàng hóa | Lấy tên hàng hóa từ dòng | Tên của dòng (`order_line.name`) |
| 5 | Số lượng | - | `line.product_qty` | Số lượng đặt hàng | Lấy số lượng sản phẩm | Số lượng của dòng (`order_line.product_qty`) |
| 6 | ĐVT | - | `line.product_uom.name` | Đơn vị tính | Lấy tên đơn vị tính | Tên đơn vị tính của dòng (`order_line.product_uom.name`) |
| 7 | Đơn giá(chưa GTGT) | - | `line.price_unit` | Đơn giá sản phẩm | Lấy đơn giá sản lừa | Đơn giá của dòng (`order_line.price_unit`) |
| 8 | ThuếGTGT | - | `line.taxes_id.amount` | Số tiền thuế | Lấy số tiền thuế từ dòng | Số tiền thuế của dòng (`order_line.taxes_id.amount`) |
| 9 | Thành tiền(VND) | - | `line.price_subtotal` | Tổng tiền hàng | Lấy tổng tiền của dòng | Tổng tiền của dòng (`order_line.price_subtotal`) |
| 1 | STT | - | `amount_by_group['tax_group_name']` | Tên nhóm thuế | Lấy tên nhóm thuế | Tên nhóm thuế của nhóm (`tax_group_name`) |
| 9 | Thành tiền(VND) | - | `amount_by_group['tax_group_amount']` | Tổng tiền nhóm thuế | Lấy tổng tiền của nhóm | Tổng tiền của nhóm (`tax_group_amount`) |
| 9 | Thành tiền(VND) | - | `subtotal['amount']` | Tổng tiền phụ | Lấy số tiền của dòng phụ | Số tiền của dòng phụ (`subtotal['amount']`) |
| 9 | Thành tiền(VND) | - | `data['_object_'].tax_totals['amount_total']` | Tổng cộng | Lấy tổng tiền thuế | Tổng tiền thuế của đơn hàng (`tax_totals['amount_total']`) |
| 3 | Đinh Văn Hùng | - | `data._object_.business_type` | Tên người đại diện | Kiểm tra loại hình kinh doanh | Loại hình kinh doanh của đơn hàng (`business_type`) |
| 7 | Phó Tổng Giám Đốc | - | `data._object_.business_type` | Chức vụ | Kiểm tra loại hình kinh doanh | Loại hình kinh doanh của đơn hàng (`business_type`) |
| 3 | Đinh Tú Tài | - | `data._object_.business_type` | Tên người đại diện | Kiểm tra loại hình kinh doanh | Loại hình kinh doanh của đơn hàng (`business_type`) |
| 1 | Tên công trình | - | `data._object_.contract_project_id.name` | Tên dự án | Lấy tên dự án | Tên dự án (`contract_project_id.name`) |
| 4 | Ngày lập | - | `data._object_.date_planned` | Ngày lập | Định dạng ngày lập | Ngày lập của đơn hàng (`date_planned`) |
| 4 | Thời hạn thanh toán | - | `data._object_'].payment_term_id.name` | Điều khoản thanh toán | Lấy tên điều khoản | Tên điều khoản thanh toán (`payment_term_id.name`) |
| 4 | Mã yêu cầu | - | `data._object_'].custom_requisition_id.name` | Mã yêu cầu | Lấy tên yêu cầu | Tên yêu cầu (`custom_requisition_id.name`) |
| 4 | Người tạo yêu cầu | - | `data._object_'].custom_requisition_id.create_uid.name` | Tên người tạo | Lấy tên người tạo yêu cầu | Tên người tạo yêu cầu (`custom_requisition_id.create_uid.name`) |
| 8 | Số điện thoại | - | `data._object_'].custom_requisition_id.create_uid.partner_id.phone` | Số điện thoại | Lấy số điện thoại người tạo | Số điện thoại của người tạo yêu cầu (`custom_requisition_id.create_uid.partner_id.phone`) |
| 4 | Người phụ trách | - | `data._object_'].contract_project_id.user_id.name` | Tên người phụ trách | Lấy tên người phụ trách | Tên người phụ trách (`contract_project_id.user_id.name`) |
| 8 | Số điện thoại | - | `data._object_'].contract_project_id.user_id.partner_id.phone` | Số điện thoại | Lấy số điện thoại người phụ trách | Số điện thoại của người phụ trách (`contract_project_id.user_id.partner_id.phone`) |
| 3 | Tên công ty | - | `data._object_.company_id.name` | Tên công ty | Lấy tên công ty | Tên công ty (`company_id.name`) |
| 2 | Số điện thoại | - | `data._object_.company_id.partner_id.phone` | Số điện thoại | Lấy số điện thoại công ty | Số điện thoại của công ty (`company_id.partner_id.phone`) |
| 3 | Số Fax | - | `data._object_.company_id.partner_id.fax` | Số Fax | Lấy số Fax công ty | Số Fax của công ty (`company_id.partner_id.fax`) |
| 3 | Website | - | `data._object_.company_id.website` | Website | Lấy website công ty | Website của công ty (`company_id.website`) |
| 1 | Tên đơn hàng | - | `data._object_.name` | Tên đơn hàng | Lấy tên đơn hàng | Tên đơn hàng (`name`) |
| 11 | Ngày lập | - | `data._object_.date_planned` | Ngày lập | Định dạng ngày lập | Ngày lập của đơn hàng (`date_planned`) |
| 13 | Tên công ty | - | `data._object_.company_id.name` | Tên công ty | Lấy tên công ty | Tên công ty (`company_id.name`) |
| 15 | Người tạo | - | `data._object_.create_uid.name` | Tên người tạo | Lấy tên người tạo | Tên người tạo (`create_uid.name`) |
| 7 | Chức vụ | - | `data._object_.create_uid.partner_id.function` | Chức vụ | Lấy chức vụ người tạo | Chức vụ của người tạo (`create_uid.partner_id.function`) |
| 16 | Số điện thoại | - | `data._object_.create_uid.partner_id.phone` | Số điện thoại | Lấy số điện thoại người tạo | Số điện thoại của người tạo (`create_uid.partner_id.phone`) |
| 16 | Email | - | `data._object_.create_uid.partner_id.email` | Email | Lấy email người tạo | Email của người tạo (`create_uid.partner_id.email`) |
| 18 | Tên đối tác | - | `data._object_.partner_id.name` | Tên đối tác | Lấy tên đối tác | Tên đối tác (`partner_id.name`) |
| 19 | Đại diện | - | `data._object_.partner_id.represent` | Người đại diện | Lấy tên người đại diện | Người đại diện của đối tác (`partner_id.represent`) |
| 19 | Chức vụ | - | `data._object_.partner_id.function` | Chức vụ | Lấy chức vụ đối tác | Chức vụ của đối tác (`partner_id.function`) |
| 19 | Đại diện | - | `data._object_.partner_id.represent` | Người đại diện | Lấy tên người đại diện | Người đại diện của đối tác (`partner_id.represent`) |
| 34 | Bằng chữ | - | `data._object_.tax_totals['amount_total']` | Số tiền bằng chữ | Chuyển đổi số tiền thành chữ | Tổng tiền thuế của đơn hàng (`tax_totals['amount_total']`) |
| 37 | Tên công trình | - | `data._object_.contract_project_id.name` | Tên dự án | Lấy tên dự án | Tên dự án (`contract_project_id.name`) |
| 38 | Ngày lập | - | `data._object_.date_planned` | Ngày lập | Định dạng ngày lập | Ngày lập của đơn hàng (`date_planned`) |
| 39 | Địa chỉ | - | `data._object_.contract_project_id.company_id.street` | Địa chỉ | Lấy địa chỉ công ty dự án | Địa chỉ của công ty dự án (`contract_project_id.company_id.street`) |
| 40 | Thời hạn thanh toán | - | `data._object_'].payment_term_id.name` | Điều khoản thanh toán | Lấy tên điều khoản | Tên điều khoản thanh toán (`payment_term_id.name`) |
| 41 | Mã yêu cầu | - | `data._object_'].custom_requisition_id.name` | Mã yêu cầu | Lấy tên yêu cầu | Tên yêu cầu (`custom_requisition_id.name`) |
| 44 | Người tạo yêu cầu | - | `data._object_'].custom_requisition_id.create_uid.name` | Tên người tạo | Lấy tên người tạo yêu cầu | Tên người tạo yêu cầu (`custom_requisition_id.create_uid.name`) |
| 44 | Số điện thoại | - | `data._object_'].custom_requisition_id.create_uid.partner_id.phone` | Số điện thoại | Lấy số điện thoại người tạo | Số điện thoại của người tạo yêu cầu (`custom_requisition_id.create_uid.partner_id.phone`) |
| 45 | Người phụ trách | - | `data._object_'].contract_project_id.user_id.name` | Tên người phụ trách | Lấy tên người phụ trách | Tên người phụ trách (`contract_project_id.user_id.name`) |
| 45 | Số điện thoại | - | `data._object_'].contract_project_id.user_id.partner_id.phone` | Số điện thoại | Lấy số điện thoại người phụ trách | Số điện thoại của người phụ trách (`contract_project_id.user_id.partner_id.phone`) |

> **Lưu ý:** Các trường dữ liệu như `date_planned`, `name`, `partner_id.name` được lấy từ các trường tương ứng trên đơn hàng mua. Các trường liên quan đến `custom_requisition_id` và `contract_project_id` được lấy từ các liên kết trên đơn hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_purchase_order.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
* In từ chứng từ Đơn hàng.
* Vòng lặp sinh dòng từ các dòng sản phẩm trong đơn hàng.
* Các dòng con được lọc theo điều kiện của mẫu in.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Purchase Order (.xlsx) được trình bày trên một trang tính duy nhất với cấu trúc phân lớp rõ ràng giữa thông tin chung, chi tiết mặt hàng và tổng hợp dữ liệu.

#### Phần đầu
Phần đầu của báo cáo hiển thị các thông tin định danh và tiêu đề chung:
- Tiêu đề: Hiển thị tên công ty ở dòng 1, thông tin liên hệ (số điện thoại, fax, website) ở dòng 2 và tên đơn hàng ở dòng 9.
- Thông tin bổ sung: Ngày lập báo cáo được định dạng theo kiểu "ngày ... tháng ... năm ...".
- Thông tin nhân sự: Tên người tạo, chức vụ, số điện thoại và email của người tạo được hiển thị tại các dòng 15 và 16.
- Thông tin đối tác: Tên đối tác, đại diện, chức vụ và các thông tin liên quan đến dự án, điều khoản thanh toán, yêu cầu tùy chỉnh được hiển thị từ dòng 18 đến dòng 45.
- Nhóm tiêu đề: Các nhóm tiêu đề gộp bao gồm:
    - I. THÔNG TIN ĐẶT HÀNG
    - II. GIAO NHẬN

#### Phần thân
Phần thân của báo cáo hiển thị danh sách các mặt hàng trong đơn hàng. Các dòng này được sắp xếp theo thứ tự chứng từ được chọn.
- Số lượng cột: 9 cột.
- Các nhóm tiêu đề gộp: Danh sách mặt hàng bao gồm các cột: STT, Chủng loại hàng hóa, Số lượng, ĐVT, Đơn giá(chưa GTGT), ThuếGTGT, Thành tiền(VND) và Ghi chú.
- Nội dung dòng: Mỗi dòng hiển thị thông tin chi tiết về sản phẩm, số lượng, đơn giá và thành tiền tương ứng.

#### Phần cuối
Phần cuối của báo cáo hiển thị các dòng tổng hợp và thông tin bổ sung:
- Tổng cộng: Hiển thị tổng số tiền chưa thuế GTGT và tổng cộng cuối cùng.
- Bằng chữ: Nội dung tổng tiền được chuyển đổi sang dạng chữ tại dòng 34.
- Thông tin bổ sung: Các thông tin về dự án, thời gian giao hàng, nơi giao hàng và hồ sơ gốc được hiển thị ở phần cuối để hoàn thiện báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | - | `i+1` | [?] | [?] | [?] | [?] |
| Chủng loại hàng hóa | - | `''.join(c for c in (line.name or '') if c.isprintable())` | [?] | [?] | [?] | [?] |
| Số lượng | - | `line.product_qty or ''` | Số lượng sản phẩm được đặt mua. | Lấy giá trị từ trường Số lượng trên từng dòng của đơn hàng. | Số lượng (line.product_qty) | [Code] |
| ĐVT | - | `line.product_uom.name or ''` | [?] | [?] | [?] | [?] |
| Đơn giá(chưa GTGT) | - | `line.price_unit or ''` | Giá trị đơn vị của sản phẩm hoặc dịch vụ tại thời điểm đặt hàng. | Lấy giá trị từ trường Đơn giá(chưa GTGT) trên dòng sản phẩm. | Đơn giá(chưa GTGT) (line.price_unit) | [Code] |
| ThuếGTGT | - | `"%s%s" % (data['_tools_']['formatLang'](line.taxes_id.amount, digits=0), '%' if line.taxes_id.amount_type != 'fixed' els` | Giá trị thuế giá trị gia tăng | Lấy giá trị từ trường Thuế GTGT (taxes_id.amount) và định dạng với 0 chữ số thập phân. | Giá trị Thuế GTGT (taxes_id.amount) | [Code] |
| Thành tiền(VND) | - | `line.price_subtotal or ''` | Tổng giá trị của các mặt hàng trong đơn hàng trước khi tính thuế và chi phí vận chuyển. | Lấy giá trị từ trường Thành tiền của từng dòng sản phẩm. | Thành tiền (line.price_subtotal) | [Code] |
| Thành tiền(VND) | - | `subtotal['amount'] or 0` | Tổng giá trị đơn hàng chưa bao gồm các loại thuế và chi phí vận chuyển. | Lấy giá trị từ trường Thành tiền của đơn hàng. | Thành tiền (subtotal) | [Code] |
| STT | - | `amount_by_group['tax_group_name']` | Số thứ tự của nhóm thuế. | Lấy từ trường tax_group_name trong dữ liệu nhóm thuế. | Tên nhóm thuế (tax_group_name) | [Code] |
| Thành tiền(VND) | - | `amount_by_group['tax_group_amount'] or 0` | Số tiền của nhóm thuế. | Lấy từ trường tax_group_amount hoặc 0. | Số tiền nhóm thuế (tax_group_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo đơn hàng cho phép xem chi tiết các mặt hàng trong đơn đặt hàng, bao gồm số lượng, đơn giá, thuế và thành tiền.

#### Cột báo cáo



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo đơn hàng.

| STT | Chủng loại hàng hóa | Số lượng | ĐVT | Đơn giá(chưa GTGT) | ThuếGTGT | Thành tiền(VND) |
|---|---|---|---|---|---|---|
| 1 | Laptop | 1 | Cái | 1000 | 100 | 1000 |
| 2 | Chuột | 2 | Cái | 50 | 10 | 100 |

Kiểm tra phép tính: 1000 + 100 = 1100 (Số liệu minh họa).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Số lượng lấy từ đâu?
Lấy giá trị từ trường Số lượng trên từng dòng của đơn hàng. Nguồn: Số lượng. Xem mục 7.

#### Cột Đơn giá(chưa GTGT) lấy từ đâu?
Lấy giá trị từ trường Đơn giá(chưa GTGT) trên dòng sản phẩm. Nguồn: Đơn giá(chưa GTGT). Xem mục 7.

#### Cột ThuếGTGT lấy từ đâu?
Lấy giá trị từ trường Thuế GTGT (taxes_id.amount) và định dạng với 0 chữ số thập phân. Nguồn: Giá trị Thuế GTGT. Xem mục 7.

#### Cột Thành tiền(VND) lấy từ đâu?
Lấy giá trị từ trường Thành tiền của từng dòng sản phẩm. Nguồn: Thành tiền. Xem mục 7.

#### Cột Thành tiền(VND) lấy từ đâu?
Lấy giá trị từ trường Thành tiền của đơn hàng. Nguồn: Thành tiền (subtotal). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng?
B.áo cáo in theo chứng từ đang chọn và không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
