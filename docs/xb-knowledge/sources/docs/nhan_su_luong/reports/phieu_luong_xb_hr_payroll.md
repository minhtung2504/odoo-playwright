---
title: Phiếu lương
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:action_report_payslip
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Phiếu lương

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Phiếu lương được sử dụng để tổng hợp và hiển thị chi tiết các khoản lương, phụ cấp và các thông tin liên quan của nhân viên trong một kỳ tính lương cụ thể. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để kiểm tra tính chính xác của dữ liệu trước khi thực hiện chi trả. Báo cáo lấy dữ liệu từ các chứng từ Phiếu lương, bao gồm thông tin cá nhân, thời gian làm việc, số giờ nghỉ phép và các dòng chi tiết thành phần lương.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ Phiếu lương.
*   Mỗi chứng từ được chọn ra các dòng từ danh sách dòng của phiếu lương và danh sách dòng kế hoạch làm thêm giờ.
*   Dòng con được lọc theo điều kiện xuất hiện trên phiếu lương.
*   Các dòng trong danh sách kế hoạch làm thêm giờ được hiển thị dựa trên quyền truy cập hệ thống.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Tiêu đề báo cáo hiển thị tên phiếu lương kèm theo tên nhân viên.
Các hàng tiêu đề cột bao gồm:
*   Thông tin nhân viên: Tên, Chức vụ, Địa chỉ, Email, Số định danh, Số tham chiếu, Tài khoản ngân hàng, Từ ngày, Đến ngày.
*   Thông tin thời gian làm việc: Giờ làm việc, Ngày làm việc, Giờ làm việc thực tế, Ngày làm việc thực tế, Giờ nghỉ phép, Ngày nghỉ phép, Giờ nghỉ không lương, Ngày nghỉ không lương.

Phần thân
Báo cáo hiển thị danh sách các dòng chi tiết dựa trên các loại dữ liệu sau:
*   Dòng chi tiết lương: Hiển thị các dòng có trên phiếu lương bao gồm Mã, Tên, Số lượng, Số tiền, Tổng cộng.
*   Dòng kế hoạch làm thêm giờ: Hiển thị các dòng trong kế hoạch làm thêm giờ bao gồm Số thứ tự, Ngày bắt đầu, Ngày kết thúc, Giờ kế hoạch, Giờ thực tế, Số tiền chuẩn, Tỷ lệ chi trả, Số tiền thêm, Số tiền làm thêm thực tế.
*   Dòng chấm công: Hiển thị số lần chấm công, Tổng giờ chấm công, Giờ chấm công hợp lệ, Giờ đến muộn, Giờ về sớm, Số lần đến muộn.

Các dòng được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối
Dòng tổng của phần làm thêm giờ hiển thị:
*   Tổng tiền chuẩn.
*   Tổng tiền thêm.
*   Tổng tiền làm thêm thực tế.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Code | Code | `t-field=line.code` | [?] | [?] | [?] | [?] |
| Name | Name | `t-field=line.name` | [?] | [?] | [?] | [?] |
| Quantity/rate | Quantity/rate | `t-field=line.quantity` | [?] | [?] | [?] | [?] |
| Amount | Amount | `t-esc=line.amount` | [?] | [?] | [?] | [?] |
| Total | Total | `t-esc=line.total` | [?] | [?] | [?] | [?] |
| # | # | `t-esc=number` | [?] | [?] | [?] | [?] |
| Start Date | Start Date | `t-field=line.date_start` | [?] | [?] | [?] | [?] |
| End Date | End Date | `t-field=line.date_end` | [?] | [?] | [?] | [?] |
| Planned Hours | Planned Hours | `t-field=line.planned_hours` | [?] | [?] | [?] | [?] |
| Actual Hours | Actual Hours | `t-field=line.actual_hours` | [?] | [?] | [?] | [?] |
| Untaxed Amount | Untaxed Amount | `t-field=line.standard_pay` | [?] | [?] | [?] | [?] |
| Pay Rate (%) | Pay Rate (%) | `t-field=line.pay_rate` | [?] | [?] | [?] | [?] |
| Taxed Amount | Taxed Amount | `t-field=line.extra_pay` | Số tiền sau thuế. | Lấy từ trường extra_pay của dòng. | Số tiền sau thuế (line.extra_pay) | [Code] |
| Sub Total | Sub Total | `t-field=line.actual_overtime_pay` | Số tiền tổng phụ. | Lấy từ trường actual_overtime_pay của dòng. | Số tiền tổng phụ (line.actual_overtime_pay) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Ví dụ

Bảng sau là ví dụ số liệu minh họa cho báo cáo Phiếu lương.

| Code | Name | Quantity/rate | Amount | Total | # | Start Date | End Date | Planned Hours | Actual Hours | Untaxed Amount | Pay Rate (%) | Taxed Amount | Sub Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OT01 | Làm thêm giờ ngày 01 | 2 | 100,000 | 200,000 | 1 | 01/01/2024 | 01/01/2024 | 8 | 10 | 50,000 | 150.00% | 100,000 | 200,000 |
| OT02 | Làm thêm giờ ngày 02 | 1 | 50,000 | 50,000 | 2 | 02/01/2024 | 02/01/2024 | 8 | 9 | 25,000 | 150.00% | 50,000 | 50,000 |
| OT03 | Làm thêm giờ ngày 03 | 3 | 150,000 | 450,000 | 3 | 03/01/2024 | 03/01/2024 | 8 | 11 | 75,000 | 150.00% | 450,000 | 450,000 |

Phép tính kiểm tra: 100,000 + 100,000 = 200,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Taxed Amount lấy từ đâu?
Lấy từ trường extra_pay của dòng. Nguồn: Số tiền sau thuế. Xem mục 7.

#### Cột Sub Total lấy từ đâu?
Lấy từ trường actual_overtime_pay của dòng. Nguồn: Số tiền tổng phụ. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
