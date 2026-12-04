---
title: Payment Summary
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_ipc_report:payment_summary_action_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Payment Summary

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Tổng hợp Thanh toán (Payment Summary) được sử dụng để tổng hợp và theo dõi các khoản thanh toán liên quan đến hồ sơ thanh toán (IPC). Báo cáo này phục vụ cho bộ phận quản lý dự án và kế toán để kiểm soát dòng tiền và tiến độ thanh toán. Dữ liệu báo cáo được trích xuất từ các chứng từ hồ sơ thanh toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu payment_summary_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ loại Báo cáo thanh toán giữa các đơn vị thi công.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên vòng lặp qua các trường `executed_value_vat_ids`, `deduction_line_ids` và `retention_ids`.
*   Các dòng con trong `executed_value_vat_ids` được lọc theo điều kiện `classification` là `in_plan` để tính toán giá trị trong kế hoạch.
*   Các dòng con trong `executed_value_vat_ids` được lọc theo điều kiện `classification` là `unplanned` để tính toán giá trị ngoài kế hoạch.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các phần sau:
- Phần đầu: Gồm các hàng tiêu đề và các ô gộp thông tin như Tên công ty, Tên dự án, Gói thầu, Địa điểm, Cột mốc thanh toán, Ngày bắt đầu, Ngày kết thúc, Chủ đầu tư/Nhà thầu, Mã tham chiếu hợp đồng, Tổng số tiền khách hàng/nhà cung cấp, Số tiền tạm ứng khách hàng/nhà cung cấp, Loại tiền tệ, Tổng giá trị thực hiện trước VAT, Tổng giá trị thực hiện sau VAT, Tổng giá trị thực hiện trong kế hoạch, Tổng giá trị thực hiện ngoài kế hoạch, Tổng thuế.
- Phần thân: Bao gồm 3 nhóm dòng dữ liệu:
    - Nhóm giá trị hợp đồng và PLHD sau VAT / Giá trị thực hiện sau VAT / Giá trị thực hiện / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát hiện ngoài hợp đồng / Thuế.
    - Nhóm III. / IV. / V. gồm các dòng Giá trị đã tạm ứng / Thu hồi tạm ứng / Các khoản khấu trừ.
    - Nhóm VI. gồm các dòng Giá trị giữ lại.
- Phần cuối: Không có dòng tổng.

#### Thứ tự dòng
Các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | - | `line.description or ''` | Cho biết nội dung mô tả của dòng dữ liệu. | Lấy giá trị từ trường description của dòng dữ liệu. | Mô tả dòng (line.description) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.previous_tax_amount or 0` | Cho biết giá trị thuế trước đó. | Lấy giá trị từ trường previous_tax_amount của dòng dữ liệu. | Thuế trước (line.previous_tax_amount) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.current_tax_amount or 0` | Cho biết giá trị thuế hiện tại. | Lấy giá trị từ trường current_tax_amount của dòng dữ liệu. | Thuế hiện tại (line.current_tax_amount) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.cumulative_tax_amount or 0` | Cho biết giá trị thuế lũy kế. | Lấy giá trị từ trường cumulative_tax_amount của dòng dữ liệu. | Thuế lũy kế (line.cumulative_tax_amount) | [Code] |
| III. / IV. / V. | - | `index+1 or ''` | Số thứ tự của dòng trong phần các khoản khấu trừ. | Lấy giá trị index cộng 1. | Số thứ tự (index) | [Code] |
| GIÁ TRỊ ĐÃ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | - | `line.description or ''` | Mô tả nội dung của dòng trong phần các khoản khấu trừ. | Lấy giá trị từ trường description. | Mô tả (description) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.previous_deduction_amount or 0` | Số tiền của khoản khấu trừ trước đó. | Lấy giá trị từ trường previous_deduction_amount. | Số tiền trước đó (previous_deduction_amount) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.amount or 0` | Số tiền của khoản khấu trừ hiện tại. | Lấy giá trị từ trường amount. | Số tiền (amount) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.cumulative_deduction_amount or 0` | Cho biết tổng các khoản khấu trừ. | Lấy giá trị từ trường cumulative_deduction_amount của dòng dữ liệu. | Các khoản khấu trừ (cumulative_deduction_amount) | [Code] |
| VI. | - | `index+1 or ''` | Số thứ tự của dòng. | Lấy giá trị từ biến index cộng 1. | Số thứ tự (index) | [Code] |
| GIÁ TRỊ GIỮ LẠI | - | `line.name or ''` | Cho biết tên loại giá trị giữ lại. | Lấy giá trị từ trường name của dòng dữ liệu. | Giá trị giữ lại (name) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.previous_retention_amount or 0` | Cho biết giá trị giữ lại trước đó. | Lấy giá trị từ trường previous_retention_amount của dòng dữ liệu. | Giá trị giữ lại (previous_retention_amount) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.planned_amount or 0` | Cho biết giá trị giữ lại theo kế hoạch. | Lấy giá trị từ trường planned_amount của dòng giữ lại. | Giá trị giữ lại theo kế hoạch (planned_amount) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.cumulative_retention_amount or 0` | Cho biết giá trị giữ lại lũy kế. | Lấy giá trị từ trường cumulative_retention_amount của dòng giữ lại. | Giá trị giữ lại lũy kế (cumulative_retention_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | THUẾ (đoán: ô gộp) | THUẾ (đoán: ô gộp) | THUẾ (đoán: ô gộp) | III. / IV. / V. | GIÁ TRI TRI ĐÃ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | VI. | GIÁ TRỊ GIỮ LẠI | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thuế GTGT 10% | 100 | 110 | 210 | 1 | Thuế GTGT | 50 | 60 | 110 | 2 | Giữ lại 5% | 20 | 30 | 50 |
| Thuế GTGT 10% | 110 | 210 | 320 | 2 | Thuế GTGT | 60 | 70 | 130 | 3 | Giữ lại 5% | 30 | 40 | 70 |
| Thuế GTGT 10% | 210 | 320 | 430 | 3 | Thuế GTGT | 70 | 80 | 150 | 4 | Giữ lại 5% | 40 | 50 | 90 |

Kiểm tra phép tính:
110 + 210 = 320 (Thuế hiện tại = Thuế trước + Thuế hiện tại) [?]
60 + 70 = 130 (Các khoản khấu trừ = Số tiền trước đó + Số tiền hiện tại) [?]
30 + 40 = 70 (Giá trị giữ lại lũy kế = Giá trị giữ lại trước đó + Giá trị giữ lại theo kế hoạch) [?]

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ lấy từ đâu?
Lấy giá trị từ trường description của dòng dữ liệu. Nguồn: Mô tả dòng. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường previous_tax_amount của dòng dữ liệu. Nguồn: Thuế trước. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường current_tax_amount của dòng dữ liệu. Nguồn: Thuế hiện tại. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy giá trị từ trường cumulative_tax_amount của dòng dữ liệu. Nguồn: Thuế lũy kế. Xem mục 7.

#### Cột III. / IV. / V. lấy từ đâu?
Lấy giá trị index cộng 1. Nguồn: Số thứ tự (index). Xem mục 7.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
