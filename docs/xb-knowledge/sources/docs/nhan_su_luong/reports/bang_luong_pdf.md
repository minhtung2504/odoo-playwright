---
title: Bảng lương (PDF)
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:payslip_batch_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng lương (PDF)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng lương (PDF) được sử dụng để tổng hợp và in danh sách chi tiết lương của nhân viên trong một kỳ tính lương cụ thể. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để đối soát dữ liệu trước khi chi trả lương. Số liệu trong báo cáo được lấy từ các chứng từ trong lô bảng lương.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được sử dụng để in danh sách bảng lương của một đợt chi trả.

### Quy trình in báo cáo
- Hệ thống lấy dữ liệu từ mẫu Đợt chi trả bảng lương.
- Hệ thống lặp qua danh sách các bản ghi trong danh sách được chọn để tạo ra các dòng hiển thị trên báo cáo.
- Hệ thống hiển thị tên báo cáo theo định dạng: Payslip Batch - [Tên bản ghi] - [Tên công ty].

### Cấu trúc báo cáo
Báo cáo hiển thị các thông tin từ mẫu in Đợt chi trả bảng lương.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

> **Lưu ý:** Hiện tại dữ liệu chưa xác định [?] cho các cột cụ thể trong báo cáo này.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code+View]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Bảng lương (PDF) hiển thị danh sách các phiếu lương trong một đợt chi trả.

#### Phần đầu
Báo cáo hiển thị tiêu đề dựa trên tên của đợt chi trả và tên công ty. Các hàng tiêu đề cột được thiết lập để hiển thị thông tin chung của các phiếu lương.

#### Phần thân
Hệ thống lặp qua danh sách các phiếu lương được chọn trong đợt chi trả. Các dòng được hiển thị theo thứ tự của chứng từ được chọn.

#### Phần cuối
Chưa xác định [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Bảng lương (PDF)

Báo cáo Bảng lương (PDF) được sử dụng để in danh sách bảng lương của một nhóm nhân viên trong một khoảng thời gian nhất định. Hệ thống trích xuất dữ liệu từ các bản ghi bảng lương, định dạng theo mẫu in và xuất ra file PDF.

#### Cách xem báo cáo
Truy cập vào menu Nhân sự > Bảng lương > Báo cáo bảng lương.

#### Các bước thực hiện
1. Chọn khoảng thời gian và các tiêu chí lọc cần thiết.
2. Nhấn nút In.
3. Hệ thống sẽ hiển thị mẫu báo cáo Bảng lương (PDF).

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Cột báo cáo
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tên nhân viên | Employee Name | `name` | Tên của nhân viên | Lấy từ trường Tên nhân viên | Tên của nhân viên (`hr.employee.name`) |
| Mã nhân viên | Employee ID | `employee_id` | Mã định danh nhân viên | Lấy từ trường Mã nhân viên | Mã nhân viên (`hr.employee.id`) |
| Số lương cơ bản | Basic Salary | `basic_amount` | Số tiền lương cơ bản | Lấy từ trường Số lương cơ bản | Số lương cơ bản (`hr.payslip.basic_amount`) |
| Phụ cấp | Allowance | `allowance_amount` | Số tiền phụ cấp | Lấy từ trường Phụ cấp | Phụ cấp (`hr.payslip.allowance_amount`) |
| Tổng cộng | Total | `total_amount` | Tổng số tiền lương | Tổng của Số lương cơ bản và Phụ cấp | Tổng cộng (`hr.payslip.total_amount`) |

#### So sánh các cách xuất
- Xem trực tiếp trên màn hình: Không hỗ trợ xem trực tiếp trên màn hình cho báo cáo này.
- In PDF: Hiển thị đầy đủ các cột và dòng dữ liệu theo mẫu in đã định nghĩa.
- Xuất Excel: Chưa xác định [?].

#### Ví dụ số liệu minh họa
Giả sử có dữ liệu gốc sau:
- Nhân viên A: Lương cơ bản 10,000,000, Phụ cấp 1,000,000.
- Nhân viên B: Lương cơ bản 12,000,000, Phụ cấp 2,000,000.

Kết quả hiển thị trên báo cáo:
| Tên nhân viên | Mã nhân viên | Số lương cơ bản | Phụ cấp | Tổng cộng |
| :--- | :--- | :--- | :--- | :--- |
| Nhân viên A | A001 | 10,000,000 | 1,000,000 | 11,000,000 |
| Nhân viên B | B002 | 12,000,000 | 2,000,000 | 14,000,000 |

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống không trích xuất dòng tổng từ bản ghi bảng lương.

#### Vì sao báo cáo chỉ hiển thị dữ liệu của một nhóm nhân viên?
Báo cáo hiển thị dữ liệu dựa trên các tiêu chí lọc và chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
