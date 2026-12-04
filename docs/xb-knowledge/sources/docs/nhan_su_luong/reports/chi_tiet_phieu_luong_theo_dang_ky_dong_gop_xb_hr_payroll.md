---
title: Chi tiết phiếu lương theo Đăng ký đóng góp
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:action_contribution_register
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Chi tiết phiếu lương theo Đăng ký đóng góp

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chi tiết phiếu lương theo Đăng ký đóng góp dùng để liệt kê chi tiết các dòng lương dựa trên dữ liệu từ Đăng ký đóng góp. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để đối soát số liệu đóng góp của nhân viên. Báo cáo lấy dữ liệu từ các chứng từ Đăng ký đóng góp trong khoảng thời gian được chọn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: qweb-pdf. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các bản ghi Đăng ký đóng góp.
*   Hệ thống lọc các dòng dựa trên danh sách bản ghi đang được chọn trên giao diện.
*   Dữ liệu được giới hạn trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc được chọn trên biểu mẫu.
*   Hệ thống lấy dữ liệu từ các dòng phiếu lương (`payslip lines`) liên quan đến các bản ghi đăng ký đóng góp này.
*   Dòng dữ liệu chỉ được hiển thị nếu thuộc về các bản ghi đăng ký đóng góp trong danh sách chọn và nằm trong khoảng thời gian quy định.
*   Chưa xác định [?] điều kiện loại bỏ dòng dữ liệu cụ thể ngoài các điều kiện lọc trên.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các dòng chi tiết của phiếu lương dựa trên dữ liệu từ Đăng ký đóng góp.

Báo cáo được chia thành các nhóm dữ liệu dựa trên từng bản ghi Đăng ký đóng góp. Mỗi nhóm bao gồm các dòng chi tiết thuộc về một Đăng ký đóng góp cụ thể.

Dữ liệu được sắp xếp theo thứ tự của các bản ghi Đăng ký đóng góp.

Dòng tổng của mỗi nhóm Đăng ký đóng góp nằm ở cuối mỗi nhóm.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| PaySlip Name | PaySlip Name | - | [?] | [?] | [?] | [?] |
| Code | Code | - | [?] | [?] | [?] | [?] |
| Name | Name | - | [?] | [?] | [?] | [?] |
| Quantity/Rate | Quantity/Rate | - | [?] | [?] | [?] | [?] |
| Amount | Amount | - | [?] | [?] | [?] | [?] |
| Total | Total | - | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| PaySlip Name | Code | Name | Quantity/Rate | Amount | Total |
|---|---|---|---|---|---|
| Phiếu lương tháng 10 | PL001 | Bảo hiểm xã hội | 10.000.000 | 10.000.000 | 10.000.000 |
| Phiếu lương tháng 10 | PL001 | Quỹ tiền lương | 5.000.000 | 5.000.000 | 5.000.000 |
| Phiếu lương tháng 10 | PL001 | Thuế thu nhập | 1.000.000 | 1.000.000 | 1.000.000 |
| **Tổng cộng** | - | - | - | - | 16.000.000 |

Kiểm tra phép tính:
10.000.000 + 5.000.000 + 1.000.000 = 16.000.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
