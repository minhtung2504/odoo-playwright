---
title: Payment Summary
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: cc1_ipc_report:payment_summary_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Payment Summary

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Tổng hợp Thanh toán (Payment Summary) được sử dụng để tổng hợp và trình bày chi tiết các khoản thanh toán, giá trị thực hiện và các khoản khấu trừ trong quá trình thi công dự án. Báo cáo này phục vụ cho bộ phận quản lý dự án và kế toán để theo dõi tiến độ thanh toán và đối chiếu số liệu giữa các giai đoạn. Dữ liệu được trích xuất từ các chứng từ thanh toán và hồ sơ nghiệm thu khối lượng hoàn thành.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu payment_summary_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Payment Summary được trích xuất từ chứng từ loại Thanh toán nội bộ công trình.

Hệ thống thực hiện các bước sau để tạo dữ liệu báo cáo:
- Duyệt qua danh sách các dòng trong trường `executed_value_vat_ids` của chứng từ để tạo các dòng dữ liệu cho phần Giá trị hợp đồng và PLHĐ sau VAT.
- Duyệt qua danh sách các dòng trong trường `deduction_line_ids` để tạo các dòng dữ liệu cho phần Các khoản khấu trừ.
- Duyệt qua danh sách các dòng trong trường `retention_ids` để tạo các dòng dữ liệu cho phần Giá trị giữ lại.
- Các dòng con trong trường `executed_value_vat_ids` được lọc theo điều kiện `classification` để phân loại vào các mục "trong kế hoạch" và "ngoài kế hoạch".

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin cơ bản như:
- Tên công ty
- Tên dự án
- Gói thầu (lấy từ đơn đặt hàng hoặc đơn mua hàng)
- Địa điểm dự án
- Cột mốc thanh toán
- Ngày bắt đầu và ngày kết thúc
- Chủ đầu tư hoặc Nhà thầu
- Số tham chiếu hợp đồng
- Tổng số tiền khách hàng hoặc nhà cung cấp
- Số tiền tạm ứng khách hàng hoặc nhà cung cấp
- Loại tiền tệ
- Tổng giá trị thực hiện trước VAT
- Tổng giá trị thực hiện sau VAT
- Tổng giá trị thực hiện trong kế hoạch
- Tổng giá trị thực hiện ngoài kế hoạch
- Tổng thuế

#### Phần thân
Các dòng dữ liệu được hiển thị theo thứ tự chứng từ được chọn, bao gồm các nhóm sau:
- Giá trị hợp đồng & PLHD sau VAT / Giá trị thực hiện sau VAT / Giá trị thực hiện / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / Thuế: Gồm 3 cột dữ liệu (Số trước, Số hiện tại, Số lũy kế).
- III. / IV. / V. Các khoản khấu trừ: Gồm 3 cột dữ liệu (Số trước, Số hiện tại, Số lũy kế).
- VI. Giá trị giữ lại: Gồm 3 cột dữ liệu (Số trước, Số hiện tại, Số lũy kế).

#### Phần cuối
Báo cáo hiển thị dòng tổng cho các giá trị sau:
- Tổng giá trị thực hiện trước VAT
- Tổng giá trị thực hiện sau VAT
- Tổng giá trị thực hiện trong kế hoạch
- Tổng giá trị thực hiện ngoài kế hoạch
- Tổng thuế
- Số tiền tạm ứng khách hàng hoặc nhà cung cấp (tùy thuộc vào loại chứng từ)

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | - | `line.description or ''` | Cho biết nội dung mô tả của dòng dữ liệu. | Lấy từ trường description của dòng dữ liệu. | Mô tả dòng (line.description) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.previous_tax_amount or 0` | Cho biết số thuế trước đó. | Lấy từ trường previous_tax_amount của dòng dữ liệu. | Thuế trước (line.previous_tax_amount) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.current_tax_amount or 0` | Cho biết số thuế hiện tại. | Lấy từ trường current_tax_amount của dòng dữ liệu. | Thuế hiện tại (line.current_tax_amount) | [Code] |
| THUẾ (đoán: ô gộp) | - | `line.cumulative_tax_amount or 0` | Cho biết tổng số thuế lũy kế. | Lấy từ trường cumulative_tax_amount của dòng dữ liệu. | Thuế lũy kế (line.cumulative_tax_amount) | [Code] |
| III. / IV. / V. | - | `index+1 or ''` | Số thứ tự của các dòng trong phần các khoản khấu trừ. | Lấy giá trị index cộng 1 từ vòng lặp deduction_line_ids. | Số thứ tự (index) | [Code] |
| GIÁ TRỊ ĐÃ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | - | `line.description or ''` | Mô tả nội dung của các khoản khấu trừ. | Lấy giá trị description từ dòng dữ liệu. | Mô tả (description) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.previous_deduction_amount or 0` | Số tiền của các khoản khấu trừ trước đó. | Lấy giá trị previous_deduction_amount từ dòng dữ liệu. | Số tiền trước đó (previous_deduction_amount) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.amount or 0` | Số tiền của các khoản khấu trừ hiện tại. | Lấy giá trị amount từ dòng dữ liệu. | Số tiền (amount) | [Code] |
| CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | - | `line.cumulative_deduction_amount or 0` | Cho biết tổng các khoản khấu trừ. | Lấy giá trị từ trường cumulative_deduction_amount của dòng dữ liệu. | Các khoản khấu trừ (cumulative_deduction_amount) | [Code] |
| VI. | - | `index+1 or ''` | Số thứ tự của dòng. | Lấy giá trị từ biến index cộng thêm 1. | Số thứ tự (index) | [Code] |
| GIÁ TRỊ GIỮ LẠI | - | `line.name or ''` | Cho biết tên hoặc mô tả của dòng giữ lại. | Lấy giá trị từ trường name của dòng dữ liệu. | Giá trị giữ lại (name) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.previous_retention_amount or 0` | Cho biết giá trị giữ lại trước đó. | Lấy giá trị từ trường previous_retention_amount của dòng dữ liệu. | Giá trị giữ lại (previous_retention_amount) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.planned_amount or 0` | Cho biết giá trị giữ lại theo kế hoạch. | Lấy từ trường planned_amount của dòng giữ lại. | Giá trị giữ lại theo kế hoạch (planned_amount) | [Code] |
| GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | - | `line.cumulative_retention_amount or 0` | Cho biết giá trị giữ lại lũy kế. | Lấy từ trường cumulative_retention_amount của dòng giữ lại. | Giá trị giữ lại lũy kế (cumulative_retention_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ | THUẾ (đoán: ô gộp) | THUẾ (đoán: ô gộp) | THUẾ (đoán: ô gộp) | III. / IV. / V. | GIÁ TRỊ́ ̉A ĐÀ TẠM ỨNG / THU HỒI TẠM ỨNG / CÁC KHOẢN KHẤU TRỪ | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | CÁC KHOẢN KHẤU TRỪ (đoán: ô gộp) | VI. | GIÁ TRỊ GIỮ LẠI | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) | GIÁ TRỊ GIỮ LẠI (đoán: ô gộp) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thuế GTGT 10% | 100 | 100 | 100 | 1 | Thuế GTGT | 0 | 100 | 100 | 2 | Giữ lại 5% | 0 | 50 | 50 |
| Thuế GTGT 10% | 200 | 200 | 200 | 2 | Thuế GTGT | 100 | 200 | 200 | 3 | Giữ lại 5% | 50 | 50 | 100 |
| Thuế GTGT 10% | 300 | 300 | 300 | 3 | Thuế GTGT | 200 | 300 | 300 | 4 | Giữ lại 5% | 100 | 100 | 150 |

Phép tính kiểm tra:
100 + 100 = 200
50 + 50 = 100

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột GIÁ TRỊ HỢP ĐỒNG & PLHĐ SAU VAT / GIÁ TRỊ THỰC HIỆN SAU VAT / GIÁ TRỊ THỰC HIỆN / Giá trị khối lượng phát sinh trong hợp đồng / Giá trị khối lượng phát sinh ngoài hợp đồng / THUẾ lấy từ đâu?
Lấy từ trường description của dòng dữ liệu. Nguồn: Mô tả dòng. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy từ trường previous_tax_amount của dòng dữ liệu. Nguồn: Thuế trước. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy từ trường current_tax_amount của dòng dữ liệu. Nguồn: Thuế hiện tại. Xem mục 7.

#### Cột THUẾ (đoán: ô gộp) lấy từ đâu?
Lấy từ trường cumulative_tax_amount của dòng dữ liệu. Nguồn: Thuế lũy kế. Xem mục 7.

#### Cột III. / IV. / V. lấy từ đâu?
Lấy giá trị index cộng 1 từ vòng lặp deduction_line_ids. Nguồn: Số thứ tự (index). Xem mục 7.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo hiển thị các chứng từ khác nhau?
Báo cáo in theo chứng từ đang chọn khi không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
