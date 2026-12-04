---
title: Chi tiết phiếu lương theo Đăng ký đóng góp
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:payslip.lines.contribution.register
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Chi tiết phiếu lương theo Đăng ký đóng góp

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Chi tiết phiếu lương theo Đăng ký đóng góp được sử dụng để kiểm tra và đối soát các dòng chi tiết trong phiếu lương dựa trên danh mục đăng ký đóng góp. Nhân sự và bộ phận kế toán lương sử dụng báo cáo này để rà soát tính chính xác của các khoản lương, phụ cấp và các khoản trích đóng bảo hiểm. Dữ liệu báo cáo được trích xuất từ các chứng từ phiếu lương và các cấu hình đăng ký đóng góp tương ứng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Mức tin cậy: [UI]

### Cách xem và khác biệt

| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print | Không kiểm tra | - |

> **Lưu ý:** Báo cáo này chỉ hỗ trợ xuất file PDF và không hỗ trợ xem trực tiếp trên màn hình hoặc xuất file Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | Ngày 01 của tháng hiện tại | Lọc theo trường Ngày bắt đầu | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Đến ngày | Ngày cuối cùng của tháng hiện tại | Lọc theo trường Đến ngày | Ảnh hưởng đến dòng phát sinh và dòng tổng. |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày cùng chọn ngày 01 và ngày cuối cùng của tháng hiện tại: Hệ thống lọc các dòng có Ngày bắt đầu và Đến ngày nằm trong khoảng này, ảnh hưởng đến dòng phát sinh và dòng tổng. Để tránh nhầm lẫn, cần kiểm tra xem dữ liệu phát sinh có nằm đúng trong tháng mục tiêu hay không.
*   Từ ngày và Đến ngày chọn cùng một ngày: Hệ thống lọc các dòng có Ngày bắt đầu và Đến ngày trùng với ngày đó, ảnh hưởng đến dòng phát sinh và dòng tổng. Cần lưu ý trường hợp dữ liệu phát sinh trong ngày có thể bị bỏ sót nếu chỉ chọn một ngày duy nhất.
*   Từ ngày và Đến ngày chọn ngoài phạm vi dữ liệu hiện có: Hệ thống lọc theo trường Ngày bắt đầu và Đến ngày, nếu không có dữ liệu trong khoảng này thì dòng phát sinh và dòng tổng sẽ không hiển thị. Cần kiểm tra lại khoảng thời gian chọn để đảm bảo bao phủ dữ liệu cần xem.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Chi tiết phiếu lương theo Đăng ký đóng góp

Báo cáo này hiển thị chi tiết các dòng thành phần của phiếu lương dựa trên thông tin đăng ký đóng góp. Hệ thống lấy dữ liệu từ các chứng từ sau:

*   Dữ liệu được lấy từ các dòng của phiếu lương (`payslip.line`) thuộc các phiếu lương có trạng thái đã duyệt hoặc đã thanh toán.
*   Hệ thống lọc dữ liệu theo công ty, khoảng thời gian và loại tài khoản dựa trên các tham số chọn từ wizard.
*   Các dòng thuộc về các phiếu lương chưa được phê duyệt hoặc không thuộc phạm vi loại tài khoản được chọn sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được nhóm theo loại tài khoản và các thông tin định danh của phiếu lương để hiển thị chi tiết từng dòng phát sinh.
*   Các dòng không có thông tin về đăng ký đóng góp hoặc không khớp với điều kiện lọc của người dùng sẽ không được đưa vào báo cáo. [?]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các dòng chi tiết của phiếu lương dựa trên thông tin đăng ký đóng góp.

Báo cáo được chia thành các nhóm dữ liệu sau:
*   Nhóm thông tin chung: Hiển thị các thông tin cơ bản của phiếu lương.
*   Nhóm chi tiết đóng góp: Hiển thị các dòng chi tiết liên quan đến các khoản đóng góp.

Thứ tự sắp xếp mặc định của báo cáo là theo Số phiếu lương.

Dòng tổng được hiển thị ở cuối báo cáo.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: Ngày 01 của tháng hiện tại. Xem mục 4.

#### Bộ lọc Đến ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: Ngày cuối cùng của tháng hiện tại. Xem mục 4.

#### Vì sao báo cáo thiếu dòng khi chọn Từ ngày và Đến ngày cùng một ngày?
Hệ thống lọc các dòng có Ngày bắt đầu và Đến ngày trùng với ngày đó. Dữ liệu phát sinh trong ngày có thể bị bỏ sót nếu chỉ chọn một ngày duy nhất.

#### Vì sao báo cáo không hiển thị dòng phát sinh và dòng tổng khi chọn khoảng thời gian ngoài phạm vi dữ liệu?
Hệ thống lọc theo trường Ngày bắt đầu và Đến ngày. Nếu không có dữ liệu trong khoảng thời gian này thì dòng phát sinh và dòng tổng sẽ không hiển thị.

#### Vì sao báo cáo không có dòng tổng riêng, số dư đầu kỳ và số dư cuối kỳ?
Báo cáo Chi tiết phiếu lương theo Đăng ký đóng góp không có dòng tổng riêng, số dư đầu kỳ và số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
