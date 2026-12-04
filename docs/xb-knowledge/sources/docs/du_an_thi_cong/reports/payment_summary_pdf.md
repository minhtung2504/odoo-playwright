---
title: Payment Summary PDF
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_ipc_report:payment_summary_action_report_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Payment Summary PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này được sử dụng để tổng hợp và trình bày chi tiết các giá trị thực hiện, các khoản khấu trừ và giá trị giữ lại của hồ sơ thanh toán. Báo cáo dành cho bộ phận quản lý dự án và kế toán để kiểm soát tiến độ thanh toán dựa trên dữ liệu từ chứng từ thanh toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu payment_summary_template_pdf.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ thuộc loại Chứng từ thanh toán vốn góp.
*   Mỗi chứng từ được chọn ra các dòng từ danh sách Danh sách giá trị VAT đã thực hiện.
*   Dòng con được lọc theo điều kiện Phân loại là Trong kế hoạch và Ngoài kế hoạch.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề, các hàng tiêu đề cột và các ô gộp. Các thông tin hiển thị tại đây bao gồm:
- Tên công ty (viết hoa).
- Tên dự án.
- Gói thầu (lấy từ đơn bán hàng nếu là biên bản nghiệm thu khách hàng, hoặc lấy từ đơn mua nếu không phải).
- Địa điểm dự án.
- Cột mốc thanh toán.
- Ngày bắt đầu và ngày kết thúc.
- Nhãn "Chủ đầu tư:" hoặc "Nhà thầu:" tùy thuộc vào loại biên bản nghiệm thu.
- Tên đơn vị thực hiện.
- Số tham chiếu hợp đồng.
- Tổng giá trị (lấy từ đơn mua nếu là biên bản nghiệm thu khách hàng, hoặc lấy từ đơn bán hàng nếu không phải).
- Số tiền tạm ứng khách hàng (nếu là biên bản nghiệm thu khách hàng) hoặc số tiền tạm ứng nhà thầu (nếu không phải).
- Tên loại tiền tệ.
- Tổng giá trị thực hiện (tổng cộng từ các dòng giá trị thực hiện sau thuế).
- Tổng giá trị thực hiện trước thuế (tổng cộng từ các dòng giá trị thực hiện trước thuế).
- Tổng giá trị thực hiện trong kế hoạch (tổng cộng từ các dòng giá trị thực hiện trước thuế có phân loại là trong kế hoạch).
- Tổng giá trị thực hiện ngoài kế hoạch (tổng cộng từ các dòng giá trị thực hiện trước thuế có phân loại là ngoài kế hoạch).
- Tổng thuế (tổng cộng từ các dòng thuế của giá trị thực hiện sau thuế).

Phần thân của báo cáo hiển thị các dòng dữ liệu dựa trên các vòng lặp sau:
- Các dòng giá trị thực hiện sau thuế: hiển thị mô tả, giá trị thuế trước kỳ, giá trị thuế kỳ này và giá trị thuế lũy kế.
- Các dòng các khoản khấu trừ: hiển thị số thứ tự, mô tả, giá trị khấu trừ trước kỳ, giá trị khấu trừ kỳ này và giá trị khấu trừ lũy kế.
- Các dòng giá trị giữ lại: hiển thị số thứ tự, tên giá trị giữ lại, giá trị giữ lại trước kỳ, giá trị giữ lại kế hoạch và giá trị giữ lại lũy kế.

Phần cuối của báo cáo hiển thị các dòng tổng:
- Dòng tổng tiền tạm ứng khách hàng (nếu là biên bản nghiệm thu khách hàng) hoặc dòng tổng tiền tạm ứng nhà thầu (nếu không phải).
- Dòng tổng giá trị thực hiện sau thuế.
- Dòng tổng giá trị thực hiện trước thuế.
- Dòng tổng giá trị thực hiện trong kế hoạch.
- Dòng tổng giá trị thực hiện ngoài kế hoạch.
- Dòng tổng thuế.

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | - | `line.description or ''` | Cho biết nội dung mô tả của dòng dữ liệu. | Lấy giá trị từ trường description của dòng. | Mô tả dòng (line.description) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.previous_tax_amount or 0` | Cho biết giá trị thuế trước đó. | Lấy giá trị từ trường previous_tax_amount của dòng. | Thuế trước đó (line.previous_tax_amount) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.current_tax_amount or 0` | Cho biết giá trị thuế hiện tại. | Lấy giá trị từ trường current_tax_amount của dòng. | Thuế hiện tại (line.current_tax_amount) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.cumulative_tax_amount or 0` | Cho biết giá trị thuế lũy kế. | Lấy giá trị từ trường cumulative_tax_amount của dòng. | Thuế lũy kế (line.cumulative_tax_amount) | [Code] |
| III. / IV. / V. | - | `index+1 or ''` | Số thứ tự của các dòng trong phần Khấu trừ. | Lấy giá trị index+1 từ vòng lặp deduction_line_ids. | Số thứ tự (index) | [Code] |
| GIÁ TRỊ ĐÃ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | - | `line.description or ''` | Mô tả nội dung của các dòng trong phần Khấu trừ. | Lấy giá trị description từ dòng dữ liệu. | Mô tả dòng (description) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.previous_deduction_amount or 0` | Số tiền khấu trừ trước đó. | Lấy giá trị previous_deduction_amount từ dòng dữ liệu. | Số tiền khấu trừ trước (previous_deduction_amount) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.amount or 0` | Số tiền khấu trừ hiện tại. | Lấy giá trị amount từ dòng dữ liệu. | Số tiền khấu trừ (amount) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.cumulative_deduction_amount or 0` | Cho biết tổng các khoản khấu trừ. | Lấy giá trị từ trường cumulative_deduction_amount của dòng dữ liệu. | Tổng các khoản khấu trừ (cumulative_deduction_amount) | [Code] |
| VI. | - | `index+1 or ''` | Số thứ tự của dòng. | Lấy giá trị từ biến index cộng thêm 1. | Số thứ tự (index) | [Code] |
| GIÁ TRỊ GIỮ LẠI | - | `line.name or ''` | Cho biết tên loại giá trị giữ lại. | Lấy giá trị từ trường name của dòng dữ liệu. | Giá trị giữ lại (name) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.previous_retention_amount or 0` | Cho biết giá trị giữ lại trước đó. | Lấy giá trị từ trường previous_retention_amount của dòng dữ liệu. | Giá trị giữ lại (previous_retention_amount) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.planned_amount or 0` | Cho biết giá trị giữ lại theo kế hoạch. | Lấy giá trị từ trường planned_amount của dòng giữ lại. | Giá trị giữ lại (planned_amount) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.cumulative_retention_amount or 0` | Cho biết giá trị giữ lại lũy kế. | Lấy giá trị từ trường cumulative_retention_amount của dòng giữ lại. | Giá trị giữ lại lũy kế (cumulative_retention_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | THUẾ (đoán: ô gộp) | THUẾ (đoán: ô gộp) | THUẾ (đoán: ô gộp) | III. / IV. / V. | GIÁ TRỊ ĐÃ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | VI. | GIÁ TRỊ GIỮ LẠI | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thuế GTGT 10% | 100 | 100 | 100 | 1 | Khấu trừ tạm ứng | 50 | 50 | 50 | 2 | Giữ lại 5% | 200 | 200 | 200 |
| Thuế GTGT 8% | 80 | 80 | 80 | 2 | Khấu trừ thiết bị | 30 | 30 | 30 | 3 | Giữ lại 2% | 100 | 100 | 100 |
| Thuế GTGT 0% | 0 | 0 | 0 | 3 | Khấu trừ khác | 10 | 10 | 10 | 4 | Giữ lại 1% | 50 | 50 | 50 |

Phép tính kiểm tra:
100 + 100 = 200 [?]
30 + 30 = 60 [?]
50 + 50 = 100 [?]

> **Lưu ý:** Các giá trị trong bảng trên là số liệu minh họa để mô tả cách hiển thị dữ liệu trên báo cáo. Các phép tính kiểm tra hiện chưa có dữ kiện xác định logic cộng dồn hoặc quy ước tính toán cụ thể từ dữ liệu đầu vào [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ lấy từ đâu?
Lấy giá trị từ trường description của dòng. Nguồn: Mô tả dòng. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường previous_tax_amount của dòng. Nguồn: Thuế trước đó. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường current_tax_amount của dòng. Nguồn: Thuế hiện tại. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường cumulative_tax_amount của dòng. Nguồn: Thuế lũy kế. Xem mục 7.

#### Cột III. / IV. / V. lấy từ đâu?
Lấy giá trị index+1 từ vòng lặp deduction_line_ids. Nguồn: Số thứ tự (index). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn khi không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
