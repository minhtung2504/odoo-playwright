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
Báo cáo Phiếu lương được sử dụng để cung cấp thông tin chi tiết về các khoản lương, phụ cấp và các loại lương khác mà nhân viên nhận được trong một kỳ lương cụ thể. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để đối soát dữ liệu chi trả, đảm bảo tính chính xác của các khoản lương trước khi thực hiện thanh toán. Dữ liệu của báo cáo được lấy từ các chứng từ Phiếu lương, bao gồm thông tin cá nhân của nhân viên, thời gian làm việc, số giờ làm việc thực tế, số giờ nghỉ phép và các dòng chi tiết thành phần lương.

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
*   Mỗi chứng từ được chọn ra các dòng từ danh sách dòng của phiếu lương và các dòng kế hoạch làm thêm giờ.
*   Dòng con được lọc theo điều kiện xuất hiện trên phiếu lương.
*   Dòng con được lọc theo quyền truy cập hệ thống.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo hiển thị thông tin chung của nhân viên bao gồm:
- Tên nhân viên
- Chức danh
- Địa chỉ
- Email
- Số định danh
- Số tham chiếu
- Tài khoản ngân hàng
- Từ ngày
- Đến ngày

Phần thân báo cáo hiển thị các thông tin về thời gian làm việc và nghỉ phép:
- Giờ làm việc định mức
- Ngày làm việc định mức
- Giờ làm việc thực tế
- Ngày làm việc thực tế
- Giờ nghỉ phép tổng cộng
- Ngày nghỉ phép tổng cộng
- Giờ nghỉ phép không lương
- Ngày nghỉ phép không lương

Báo cáo bao gồm 3 nhóm tiêu đề gộp và các dòng dữ liệu tương ứng:
1. Nhóm thông tin chung (5 cột): Mã, Tên, Số lượng/đơn giá, Số tiền, Tổng cộng.
2. Nhóm kế hoạch làm thêm giờ (9 cột): Số thứ tự, Ngày bắt đầu, Ngày kết thúc, Giờ kế hoạch, Giờ thực tế, Số tiền chuẩn, Tỷ lệ thanh toán (%), Số tiền vượt mức, Tổng cộng.
3. Nhóm chấm công (6 cột): Số thứ tự chấm công, Tổng giờ chấm công, Giờ chấm công hợp lệ, Giờ đến muộn, Giờ về sớm, Số lần đến muộn.

#### Vòng lặp sinh dòng
Hệ thống duyệt qua các chứng từ được chọn để hiển thị dữ liệu. Với mỗi chứng từ, hệ thống thực hiện các vòng lặp sau:
- Vòng lặp dòng lương: Lấy các dòng có hiển thị trên phiếu lương.
- Vòng lặp kế hoạch làm thêm giờ: Lấy các dòng trong kế hoạch làm thêm giờ.
- Vòng lặp dòng lương (lặp lại): Lấy các dòng có hiển thị trên phiếu lương.

#### Dòng tổng
Báo cáo có dòng tổng cho nhóm kế hoạch làm làm thêm giờ bao gồm:
- Tổng số tiền chuẩn
- Tổng số tiền vượt mức
- Tổng số tiền làm thêm thực tế

Phần cuối của báo cáo hiển thị các thông tin bổ sung từ module chấm công:
- Số thứ tự chấm công
- Tổng giờ chấm công
- Giờ chấm công hợp lệ
- Giờ đến muộn
- Giờ về sớm
- Số lần đến muện

> **Lưu ý:** Thứ tự hiển thị của các dòng dữ liệu tuân theo thứ tự của chứng từ được chọn trong hệ thống.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Code | Code | `t-field=line.code` | [?] | [?] | [?] | [?] |
| Name | Name | `t-field=line.name` | [?] | [?] | [?] | [?] |
| Quantity/rate | Quantity/rate | `t-field=line.quantity` | [?] | [?] | [?] | [?] |
| Amount | Amount | `t-esc=line.amount` | [?] | [?] | [?] | [?] |
| Total | Total | `t-esc=line.total` | Tổng cộng của từng dòng chi tiết. | Lấy giá trị từ trường Total của dòng chi tiết. | Tổng cộng của dòng chi tiết (line.total) | [Code] |
| # | # | `t-esc=number` | Số thứ tự của dòng. | Lấy giá trị từ trường number. | Số thứ tự (number) | [Code] |
| Start Date | Start Date | `t-field=line.date_start` | Ngày bắt đầu của dòng. | Lấy giá trị từ trường date_start của dòng. | Ngày bắt đầu (line.date_start) | [Code] |
| End Date | End Date | `t-field=line.date_end` | Ngày kết thúc của dòng. | Lấy giá trị từ trường date_end của dòng. | Ngày kết thúc (line.date_end) | [Code] |
| Planned Hours | Planned Hours | `t-field=line.planned_hours` | [?] | [?] | [?] | [?] |
| Actual Hours | Actual Hours | `t-field=line.actual_hours` | [?] | [?] | [?] | [?] |
| Untaxed Amount | Untaxed Amount | `t-field=line.standard_pay` | [?] | [?] | [?] | [?] |
| Pay Rate (%) | Pay Rate (%) | `t-field=line.pay_rate` | [?] | [?] | [?] | [?] |
| Taxed Amount | Taxed Amount | `t-field=line.extra_pay` | Số tiền sau thuế. | Lấy từ trường extra_pay của dòng. | Số tiền sau thuế (line.extra_pay) | [Code] |
| Sub Total | Sub Total | `t-field=line.actual_overtime_pay` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Code | Name | Quantity/rate | Amount | Total | # | Start Date | End Date | Planned Hours | Actual Hours | Untaxed Amount | Pay Rate (%) | Taxed Amount | Sub Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L01 | Làm thêm giờ | 10 | 100,000 | 1,000,000 | 1 | 01/01/2024 | 01/01/2024 | 8 | 10 | 0 | 100% | 1,000,000 | 1,000,000 |
| L02 | Phụ cấp | 1 | 500,000 | 500,000 | 2 | 01/01/2024 | 01/01/2024 | 8 | 8 | 0 | 100% | 500,000 | 500,000 |
| L03 | Thưởng | 1 | 200,000 | 200,000 | 3 | 01/01/2024 | 01/01/2024 | 8 | 8 | 0 | 100% | 200,000 | 200,000 |

Kiểm tra phép tính:
1,000,000 (L01) + 500,000 (L02) + 200,000 (L03) = 1,700,000 (Tổng cộng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Total lấy từ đâu?
Lấy giá trị từ trường Total của dòng chi tiết. Nguồn: Tổng cộng của dòng chi tiết. Xem mục 7.

#### Cột # lấy từ đâu?
Lấy giá trị từ trường number. Nguồn: Số thứ tự (number). Xem mục 7.

#### Cột Start Date lấy từ đâu?
Lấy giá trị từ trường date_start của dòng. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Cột End Date lấy từ đâu?
Lấy giá trị từ trường date_end của dòng. Nguồn: Ngày kết thúc. Xem mục 7.

#### Cột Taxed Amount lấy từ đâu?
Lấy từ trường extra_pay của dòng. Nguồn: Số tiền sau thuế. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
