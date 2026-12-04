---
title: F4 - Payment & Advance Summary (PDF)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_subcontractor_contract_advance_payment_request:f4_ipc_construction_report_action_report_pdf
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# F4 - Payment & Advance Summary (PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo F4 - Payment & Advance Summary (PDF) được sử dụng để tổng hợp và trình bày chi tiết các khoản thanh toán và tạm ứng trong quá trình nghiệm thu công trình. Báo cáo này phục vụ cho bộ phận quản lý dự án và bộ phận kế toán để kiểm soát dòng tiền, đối chiếu số liệu giữa các giai đoạn nghiệm thu. Dữ liệu được trích xuất từ các chứng từ nghiệm thu công trình và các phiếu chi liên quan đến việc thanh toán hoặc thu hồi tạm ứng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo in từ chứng từ nghiệm thu công trình.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên danh sách các mục chi phí liên quan đến đơn mua hàng.
Dòng con được lọc theo điều kiện là các bản ghi có trạng thái đã thanh toán.
Dòng con được lọc theo điều kiện là các bản ghi có nhật ký giữ lại khớp với nhật ký hiện tại.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Tiêu đề báo cáo bao gồm các thông tin: tên dự án, gói thầu, số hợp đồng, ngày ký hợp đồng, tên nhà thầu và cột thanh toán. Các thông tin này được trình bày trên các hàng tiêu đề.
Báo cáo có các hàng tiêu đề cột gồm: STT, Nội dung, ĐVT, Giá trị nghiệm thu (Trước VAT), Thuế VAT (...%), Giá trị nghiệm thu (Bao gồm VAT), Thu hồi tạm ứng, Giá trị khấu trừ, Giá trị thanh toán tạm ứng và Ghi chú.
Phần chữ ký bao gồm các hàng tiêu đề cho: ngày tháng năm, PHÒNG KIỂM SOÁT CHI PHÍ HỢP ĐỒNG, và các vị trí ký của Chuyên viên Tổ kinh tế, Trưởng phòng và đóng dấu.

#### Phần thân
Báo cáo hiển thị các dòng dữ liệu theo thứ tự chứng từ được chọn. Các dòng bao gồm:
1. Dòng Tạm ứng: Hiển thị thông tin từ các bản ghi liên quan đến chi phí nhân sự của đơn hàng.
2. Dòng Thanh toán: Hiển thị các thông tin từ các mốc thanh toán của chứng từ thanh toán.
3. Dòng dữ liệu chi tiết: Hiển thị các giá trị nghiệm thu, thuế, thu hồi tạm ứng, khấu trừ và giá trị thanh toán hiện tại của từng mốc thanh toán.
4. Dòng giữ lại: Hiển thị tổng số tiền giữ lại dựa trên nhật ký kế toán được chọn.

#### Phần cuối
Báo cáo có dòng Tổng cộng hiển thị tổng các giá trị:
- Tổng trước VAT
- Tổng thuế VAT
- Tổng sau VAT
- Tổng thu hồi tạm ứng
- Tổng khấu trừ
- Tổng thanh toán
- Tỷ lệ phần trăm thanh toán (Tính bằng cách lấy Tổng thanh toán chia cho Tổng sau VAT và nhân với 100).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `t-out=str(sequence)` | Số thứ tự của dòng trong báo cáo. | Lấy từ biến sequence. | Số thứ tự (sequence) | [Code] |
| Nội dung | Nội dung | `t-field=sheet.name` | Nội dung của dòng báo cáo. | Lấy từ trường payment_milestone của đối tượng IPC. | Nội dung (payment_milestone) | [Code] |
| ĐVT | ĐVT | `t-field=sheet.currency_id.name` | Đơn vị tính của dòng báo cáo. | Lấy từ trường currency_id.name của đối tượng IPC. | Đơn vị tính (currency_id.name) | [Code] |
| Giá trị nghiệm thu (Trước VAT) | Giá trị nghiệm thu (Trước VAT) | - | Giá trị nghiệm thu trước thuế VAT. | Lấy từ trường executed_value_before_vat_amount của đối tượng IPC. | Giá trị nghiệm thu (executed_value_before_vat_amount) | [Code] |
| Thuế VAT (...%) | Thuế VAT (...%) | - | Cho biết số tiền thuế GTGT. | Lấy giá trị từ trường executed_value_vat_amount của đối tượng ipc. | Số tiền thuế GTGT (executed_value_vat_amount) | [Code] |
| Giá trị nghiệm thu (Bao gồm VAT) | Giá trị nghiệm thu (Bao gồm VAT) | - | Cho biết tổng giá trị nghiệm thu sau thuế. | Lấy giá trị từ trường executed_value_after_vat_amount của đối tượng ipc. | Giá trị nghiệm thu sau thuế (executed_value_after_vat_amount) | [Code] |
| Thu hồi tạm ứng | Thu hồi tạm ứng | - | Cho biết số tiền thu hồi tạm ứng. | Lấy giá trị từ trường advance_recovery_amount của đối tượng ipc. | Số tiền thu hồi tạm ứng (advance_recovery_amount) | [Code] |
| Giá trị khấu trừ | Giá trị khấu trừ | - | Cho biết số tiền bị khấu trừ. | Lấy giá trị từ trường deduction_amount của đối tượng ipc. | Giá trị khấu trừ (deduction_amount) | [Code] |
| (cột 9) | - | `t-esc=sheet.approved_amount ; t-esc=sheet.paid_amount` | Cho biết giá trị được phê duyệt và giá trị đã thanh toán của các dòng Tạm ứng. | Lấy giá trị từ trường approved_amount và paid_amount của đối tượng sheet. | Giá trị phê duyệt và thanh toán (sheet.approved_amount, sheet.paid_amount) | [?] |
| Giá trị thanh toán tạm ứng | Giá trị thanh toán tạm ứng | - | Cho biết giá trị thanh toán của các dòng Thanh toán. | Lấy giá trị từ trường current_payment_amount của đối tượng ipc. | Giá trị thanh toán hiện tại (ipc.current_payment_amount) | [?] |
| Ghi chú | Ghi chú | - | Cho biết nội dung ghi chú cho các dòng Thanh toán. | Lấy giá trị từ trường ghi chú của đối tượng ipc. | Ghi chú (ipc.current_payment_amount) | [?] |
| ......, ngày .... tháng .... năm .... | ......, ngày .... tháng .... năm .... | - | Cho biết thông tin ngày tháng của báo cáo. | Lấy giá trị từ trường ngày tháng của đối tượng o. | Ngày báo cáo (o.purchase_order_id.contract_date) | [?] |
| (cột 2) | - | - | Cột này hiển thị nội dung của cột 2. | Lấy giá trị từ trường payment_milestone (payment_milestone). | Nội dung thanh toán (payment_milestone) | [Code] |
| ......, ngày .... tháng .... năm .... | ......, ngày .... tháng .... năm .... | - | Cột này hiển thị ngày ký của báo cáo. | Lấy giá trị từ trường contract_date (contract_date) và định dạng lại thành Ngày/Tháng/Năm. | Ngày ký hợp đồng (contract_date) | [Code] |
| PHÒNG KIỂM SOÁT CHI PHÍ HỢP ĐỒNG | PHÒNG KIỂM SOÁT CHI PHÍ HỢP ĐỒNG | - | Cột này hiển thị tên phòng ban kiểm soát. | Hiển thị giá trị cố định. | PHÒNG KIỂM SOÁT CHI PHÍ HỢP ĐỒNG | [Code] |
| (cột 5) | - | - | Cột này hiển thị giá trị của cột 5. | Lấy giá trị từ trường executed_value_before_vat_amount (executed_value_before_vat_amount). | Giá trị nghiệm thu (Trước VAT) (executed_value_before_vat_amount) | [Code] |
| (cột 6) | - | - | Cột này hiển thị giá trị thanh toán tạm ứng. | Lấy giá trị từ trường current_payment_amount của đối tượng. | Giá trị thanh toán tạm ứng (current_payment_amount) | [Code] |
| [Trưởng P.KSCPHĐ ký chính thức Chuyên viên Tổ kinh tế P.KSCPHĐ ký nháy] | [Trưởng P.KSCPHĐ ký chính thức Chuyên viên Tổ kinh tế P.KSCPHĐ ký nháy] | - | Cột này dành cho chữ ký của Trưởng phòng Kiểm soát chi phí hợp đồng và Chuyên viên Tổ kinh tế. | Hiển thị nội dung văn bản cố định. | Trưởng P.KSCPHĐ ký chính thức Chuyên viên Tổ kinh tế P.KSCPHĐ ký nháy | [Code] |
| (cột 8) | - | - | Cột này hiển thị giá trị thu hồi tạm ứng. | Lấy giá trị từ trường advance_recovery_amount của đối tượng. | Giá trị thu hồi tạm ứng (advance_recovery_amount) | [Code] |
| [Ký chính thức và đóng dấu] | [Ký chính thức và đóng dấu] | - | Cột này dành cho chữ ký và đóng dấu của đơn vị. | Hiển thị nội dung văn bản cố định. | Ký chính thức và đóng dấu | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Nội dung | ĐVT | Giá trị nghiệm thu (Trước VAT) | Thuế VAT (...%) | Giá trị nghiệm thu (Bao gồm VAT) | Thu hồi tạm ứng | Giá trị khấu trừ |
|---|---|---|---|---|---|---|---|
| 1 | Thanh toán đợt 1 | VNĐ | 100,000,000 | 10,000,000 | 110,000,000 | 0 | 0 |
| 2 | Thanh toán đợt 2 | VNĐ | 200,000,000 | 20,000,000 | 220,000,000 | 50,000,000 | 10,000,000 |
| 3 | Tạm ứng đợt 3 | VNĐ | 300,000,000 | 30,000,000 | 330,000,000 | 100,000,000 | 0 |

Phép tính kiểm tra:
100,000,000 (Giá trị nghiệm thu Trước VAT) + 10,000,000 (Thuế VAT) = 110,000,000 (Giá trị nghiệm thu Bao gồm VAT)

*Số liệu trên là số liệu minh họa.*

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy từ biến sequence. Nguồn: Số thứ tự (sequence). Xem mục 7.

#### Cột Nội dung lấy từ đâu?
Lấy từ trường payment_milestone của đối tượng IPC. Nguồn: Nội dung. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy từ trường currency_id.name của đối tượng IPC. Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Giá trị nghiệm thu (Trước VAT) lấy từ đâu?
Lấy từ trường executed_value_before_vat_amount của đối tượng IPC. Nguồn: Giá trị nghiệm thu. Xem mục 7.

#### Cột Thuế VAT (...%) lấy từ đâu?
Lấy giá trị từ trường executed_value_vat_amount của đối tượng ipc. Nguồn: Số tiền thuế GTGT. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
