---
title: Payment Summary PDF
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_ipc_report:payment_summary_action_report_pdf
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Payment Summary PDF

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo này được sử dụng để tổng hợp và trình bày chi tiết các giá trị thực hiện, các khoản khấu trừ và giá trị giữ lại của hồ sơ thanh toán. Báo cáo dành cho bộ phận quản lý dự án và kế toán để kiểm soát tiến độ thanh toán dựa trên các dữ liệu từ chứng từ thanh toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu payment_summary_template_pdf.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ thuộc loại Chứng từ thanh toán vốn đầu tư dự án.
*   Mỗi chứng từ được chọn ra các dòng từ danh sách Giá trị thực hiện thuế GTGT.
*   Các dòng con trong danh sách Giá trị thực hiện thuế GTGT được lọc theo điều kiện Phân loại là Trong kế hoạch để tính toán giá trị trong hợp đồng.
*   Các dòng con trong danh sách Giá trị thực hiện thuế GTGT được lọc theo điều kiện Phân loại là Ngoài kế hoạch để tính toán giá trị ngoài hợp đồng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo bao gồm tên công ty, tên dự án, gói thầu, địa điểm và các thông tin định danh khác như mốc thanh toán, ngày bắt đầu, ngày kết thúc. Các hàng tiêu đề cột bao gồm các thông tin về chủ đầu tư/nhà thầu, số tham chiếu hợp đồng, tổng số tiền thanh toán, số tiền tạm ứng và các thông tin về tiền tệ.

#### Phần thân
Phần thân báo cáo hiển thị các dòng dữ liệu dựa trên thứ tự chứng từ được chọn. Các nhóm dữ liệu bao gồm:
- Giá trị hợp đồng & PLHD sau VAT / Giá trị thực hiện sau VAT / Giá trị thực hiện / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ: Hiển thị các dòng chi tiết về giá trị thực hiện và thuế tương ứng.
- III. / IV. / V. Các khoản khấu trừ: Hiển thị các dòng liên quan đến các khoản khấu trừ.
- VI. Giá trị giữ lại: Hiển thị các dòng liên quan đến giá trị giữ lại.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | - | `line.description or ''` | Cho biết nội dung mô tả của dòng dữ liệu. | Lấy giá trị từ trường description của dòng. | Mô tả dòng (line.description) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.previous_tax_amount or 0` | Cho biết giá trị thuế trước đó. | Lấy giá trị từ trường previous_tax_amount của dòng, mặc định là 0. | Thuế trước (line.previous_tax_amount) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.current_tax_amount or 0` | Cho biết giá trị thuế hiện tại. | Lấy giá trị từ trường current_tax_amount của dòng, mặc định là 0. | Thuế hiện tại (line.current_tax_amount) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.cumulative_tax_amount or 0` | Cho biết giá trị thuế lũy kế. | Lấy giá trị từ trường cumulative_tax_amount của dòng, mặc định là 0. | Thuế lũy kế (line.cumulative_tax_amount) | [Code] |
| III. / IV. / V. | - | `index+1 or ''` | Số thứ tự của dòng trong phần Khấu trừ. | Lấy giá trị index + 1 từ vòng lặp deduction_line_ids. | Số thứ tự (index) | [Code] |
| GIÁ TRỊ ĐÃ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | - | `line.description or ''` | Nội dung của dòng trong phần Khấu trừ. | Lấy giá trị description từ dòng dữ liệu. | Mô tả dòng (description) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.previous_deduction_amount or 0` | Số tiền khấu trừ trước đó. | Lấy giá trị previous_deduction_amount từ dòng dữ liệu. | Số tiền khấu trừ trước (previous_deduction_amount) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.amount or 0` | Số tiền khấu trừ hiện tại. | Lấy giá trị amount từ dòng dữ liệu. | Số tiền khấu trừ (amount) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.cumulative_deduction_amount or 0` | Cho biết tổng giá trị các khoản khấu trừ. | Lấy giá trị từ trường cumulative_deduction_amount của dòng dữ liệu. | Tổng giá trị khấu trừ tích lũy (deduction_line.cumulative_deduction_amount) | [Code] |
| VI. | - | `index+1 or ''` | Số thứ tự của dòng. | Lấy giá trị index cộng 1. | Số thứ tự (index) | [Code] |
| GIÁ TRỊ GIỮ LẠI | - | `line.name or ''` | Cho biết tên loại giá trị giữ lại. | Lấy giá trị từ trường name của dòng dữ liệu. | Tên dòng giữ lại (deduction_line.name) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.previous_retention_amount or 0` | Cho biết giá trị giữ lại trước đó. | Lấy giá trị từ trường previous_retention_amount của dòng dữ liệu. | Giá trị giữ lại trước đó (retention.previous_retention_amount) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.planned_amount or 0` | Cho biết giá trị giữ lại theo kế hoạch. | Lấy giá trị từ trường planned_amount của dòng giữ lại. | Giá trị giữ lại (planned_amount) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.cumulative_retention_amount or 0` | Cho biết giá trị giữ lại lũy kế. | Lấy giá trị từ trường cumulative_retention_amount của dòng giữ lại. | Giá trị giữ lại lũy kế (cumulative_retention_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | THUẾ (đoán: ô gộp) | THUẾ (đoán: ô gộp) | THUẾ (đoán: ô gộp) | III. / IV. / V. | GIÁ TRI JA ĐÃ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | VI. | GIÁ TRỊ GIỮ LẠI | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nội dung mô tả 1 | 100 | 100 | 200 | 1 | Nội dung khấu trừ 1 | 50 | 50 | 100 | 2 | Nội dung giữ lại 1 | 200 | 200 | 400 |
| Nội dung mô tả 2 | 200 | 200 | 400 | 2 | Nội dung khấu trừ 2 | 100 | 100 | 200 | 3 | Nội dung giữ lại 2 | 300 | 300 | 600 |
| Nội dung mô tả 3 | 300 | 300 | 600 | 3 | Nội dung khấu trừ 3 | 150 | 150 | 300 | 4 | Nội dung giữ lại 3 | 400 | 400 | 800 |

Kiểm tra phép tính:
100 + 100 = 200
50 + 50 = 100
200 + 200 = 400
300 + 300 = 600
150 + 150 = 300
400 + 400 = 800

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
Lấy giá trị từ trường previous_tax_amount của dòng, mặc định là 0. Nguồn: Thuế trước. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường current_tax_amount của dòng, mặc định là 0. Nguồn: Thuế hiện tại. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường cumulative_tax_amount của dòng, mặc định là 0. Nguồn: Thuế lũy kế. Xem mục 7.

#### Cột III. / IV. / V. lấy từ đâu?
Lấy giá trị index + 1 từ vòng lặp deduction_line_ids. Nguồn: Số thứ tự (index). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo hiển thị dữ liệu của nhiều chứng từ?
Báo cáo in theo chứng từ đang chọn khi không có bộ lọc nào được thiết lập.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
