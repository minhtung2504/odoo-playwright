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
Báo cáo này được sử dụng để tổng hợp và trình bày chi tiết các khoản thanh toán và tạm ứng của nhà thầu trong quá trình thi công dự án. Bộ phận quản lý dự án và bộ phận kiểm soát chi phí hợp đồng sử dụng báo cáo này để đối chiếu số liệu thực tế với các mốc nghiệm thu. Dữ liệu được trích xuất từ các chứng từ nghiệm thu thanh toán và các phiếu chi liên quan đến việc thanh toán tạm ứng.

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
Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên danh sách các phiếu chi phí liên quan đến đơn mua hàng của chứng từ đó.
Mẫu in hiển thị các dòng dữ liệu cho phần Tạm ứng và phần Thanh toán.
Dòng dữ liệu của các phiếu chi phí được lọc theo danh sách các phiếu chi phí thuộc đơn mua hàng của chứng từ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm các hàng tiêu đề cột với các nhóm sau:
- STT
- Nội dung
- ĐVT
- Giá trị nghiệm thu (Trước VAT)
- Thuế VAT (...%)
- Giá trị nghiệm thu (Bao gồm VAT)
- Thu hồi tạm ứng
- Giá trị khấu trừ
- Giá trị thanh toán tạm ứng
- Ghi chú

Phần đầu còn bao gồm các thông tin bổ sung về ngày tháng và các khu vực ký duyệt của Phòng Kiểm soát chi phí hợp đồng.

Phần thân
Các dòng dữ liệu được hiển thị theo thứ tự chứng từ được chọn. Nội dung bao gồm:
- Dòng Tạm ứng: Hiển thị danh sách các mục từ đơn mua hàng.
- Dòng Thanh toán: Hiển thị các thông tin chi tiết của các đợt thanh toán bao gồm giá trị trước VAT, thuế VAT, giá trị sau VAT, số tiền thu hồi tạm ứng và giá trị khấu trừ.
- Cột Giá trị thanh toán tạm ứng: Hiển thị số tiền thanh toán hiện tại và số tiền giữ lại tại các sổ nhật ký.

Phần cuối
Báo cáo hiển thị dòng Tổng cộng cho các trường sau:
- Tổng cộng trước VAT
- Tổng cộng thuế VAT
- Tổng cộng sau VAT
- Tổng thu hồi tạm ứng
- Tổng khấu trừ
- Tổng thanh toán
- Tỷ lệ phần trăm thanh toán (Tính bằng cách lấy Tổng thanh toán chia cho Tổng sau VAT và nhân với 100).

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `t-out=str(sequence)` | Số thứ tự của dòng trong báo cáo. | Lấy từ biến sequence. | Số thứ tự (sequence) | [Code] |
| Nội dung | Nội dung | `t-field=sheet.name` | Nội dung của dòng báo cáo. | Lấy từ trường payment_milestone của đối tượng ipc. | Nội dung (payment_milestone) | [Code] |
| ĐVT | ĐVT | `t-field=sheet.currency_id.name` | Đơn vị tính của dòng báo cáo. | Lấy từ trường currency_id.name của đối tượng ipc. | Đơn vị tính (currency_id.name) | [Code] |
| Giá trị nghiệm thu (Trước VAT) | Giá trị nghiệm thu (Trước VAT) | - | Giá trị nghiệm thu trước thuế VAT. | Lấy từ trường executed_value_before_vat_amount của đối tượng ipc. | Giá trị nghiệm thu (executed_value_before_vat_amount) | [Code] |
| Thuế VAT (...%) | Thuế VAT (...%) | - | Cho biết số tiền thuế giá trị gia tăng. | Lấy từ trường executed_value_vat_amount của đối tượng ipc. | Số tiền thuế VAT (executed_value_vat_amount) | [Code] |
| Giá trị nghiệm thu (Bao gồm VAT) | Giá trị nghiệm thu (Bao gồm VAT) | - | Cho biết tổng giá trị nghiệm thu sau thuế. | Lấy từ trường executed_value_after_vat_amount của đối tượng ipc. | Giá trị nghiệm thu sau thuế (executed_value_after_vat_amount) | [Code] |
| Thu hồi tạm ứng | Thu hồi tạm ứng | - | Cho biết số tiền thu hồi tạm ứng. | Lấy từ trường advance_recovery_amount của đối tượng ipc. | Số tiền thu hồi tạm ứng (advance_recovery_amount) | [Code] |
| Giá trị khấu trừ | Giá trị khấu trừ | - | Cho biết số tiền bị khấu trừ. | Lấy từ trường deduction_amount của đối tượng ipc. | Số tiền bị khấu trừ (deduction_amount) | [Code] |
| (cột 9) | - | `t-esc=sheet.approved_amount ; t-esc=sheet.paid_amount` | Cho biết giá trị được phê duyệt và thanh toán của các bản ghi. | Lấy giá trị từ trường approved_amount và paid_amount của đối tượng sheet. | Giá trị phê duyệt và thanh toán (sheet.approved_amount, sheet.paid_amount) | [Code] |
| Giá trị thanh toán tạm ứng | Giá trị thanh toán tạm ứng | - | Cho biết giá trị thanh toán của các bản ghi. | Tính bằng tổng của total_payment cộng với sheet.approved_amount hoặc sheet.paid_amount tùy vào dòng. | Giá trị thanh toán (total_payment + sheet.approved_amount, total_payment + sheet.paid_amount) | [Code] |
| Ghi chú | Ghi chú | - | Cho biết nội dung ghi chú của bản ghi. | Lấy từ trường ghi chú của đối tượng. | Ghi chú (t-field=Ghi chú) | [Code] |
| ......, ngày .... tháng .... năm .... | ......, ngày .... tháng .... năm .... | - | Cho biết thông tin ngày tháng của bản ghi. | Lấy từ trường ngày tháng của đối tượng. | Ngày tháng (t-out=o.purchase_order_id.contract_date.strftime('Ngày %d Tháng %m Năm %Y')) | [Code] |
| (cột 2) | - | - | Cột này hiển thị nội dung của cột 2. | Lấy giá trị từ trường payment_milestone (payment_milestone). | Nội dung thanh toán (payment_milestone) | [Code] |
| ......, ngày .... tháng .... năm .... | ......, ngày .... tháng .... năm .... | - | Cột này hiển thị ngày ký của báo cáo. | Lấy giá trị từ trường contract_date (contract_date) và định dạng lại thành Ngày/Tháng/Năm. | Ngày ký hợp đồng (contract_date) | [Code] |
| PHÒNG KIỂM SOÁT CHI PHÍ HỢP ĐỒNG | PHÒNG KIỂM SOÁT CHI PHÍ HỢP ĐỒNG | - | Cột này hiển thị tên phòng ban kiểm soát. | Hiển thị văn bản cố định. | PHÒNG KIỂM SOÁT CHI PHÍ HỢP ĐỒNG | [Code] |
| (cột 5) | - | - | Cột này hiển thị giá trị của cột 5. | Lấy giá trị từ trường executed_value_before_vat_amount (executed_value_before_vat_amount). | Giá trị nghiệm thu (Trước VAT) (executed_value_before_vat_amount) | [Code] |
| (cột 6) | - | - | [?] | [?] | [?] | [?] |
| [Trưởng P.KSCPHĐ ký chính thức Chuyên viên Tổ kinh tế P.KSCPHĐ ký nháy] | [Trưởng P.KSCPHĐ ký chính thức Chuyên viên Tổ kinh tế P.KSCPHĐ ký nháy] | - | [?] | [?] | [?] | [?] |
| (cột 8) | - | - | [?] | [?] | [?] | [?] |
| [Ký chính thức và đóng dấu] | [Ký chính thức và đóng dấu] | - | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Nội dung | ĐVT | Giá trị nghiệm thu (Trước VAT) | Thuế VAT (...%) | Giá trị nghiệm thu (Bao gồm VAT) | Thu hồi tạm ứng | Giá trị khấu trừ | Giá trị thanh toán tạm ứng | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Đợt 1 | VNĐ | 100,000,000 | 10,000,000 | 110,000,000 | 20,000,000 | 5,000,000 | 110,000,000 | Đã nghiệm thu |
| 2 | Đợt 2 | VNĐ | 200,000,000 | 20,000,000 | 220,000,000 | 50,000,000 | 220,000,000 | Chờ thanh toán |
| 3 | Tổng cộng | VNĐ | 300,000,000 | 30,000,000 | 330,000,000 | 70,000,000 | 330,000,000 | - |

Phép tính kiểm tra:
100,000,000 (Giá trị nghiệm thu Trước VAT) + 10,000,000 (Thuế VAT) = 110,000,000 (Giá trị nghiệm thu Bao gồm VAT)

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
Lấy từ trường payment_milestone của đối tượng ipc. Nguồn: Nội dung. Xem mục 7.

#### Cột ĐVT lấy từ đâu?
Lấy từ trường currency_id.name của đối tượng ipc. Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Giá trị nghiệm thu (Trước VAT) lấy từ đâu?
Lấy từ trường executed_value_before_vat_amount của đối tượng ipc. Nguồn: Giá trị nghiệm thu. Xem mục 7.

#### Cột Thuế VAT (...%) lấy từ đâu?
Lấy từ trường executed_value_vat_amount của đối tượng ipc. Nguồn: Số tiền thuế VAT. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng. Dòng tổng và số dư được tính toán dựa trên các chứng từ đang chọn.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn. Nếu không chọn chứng từ, báo cáo sẽ hiển thị dữ liệu của các chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
