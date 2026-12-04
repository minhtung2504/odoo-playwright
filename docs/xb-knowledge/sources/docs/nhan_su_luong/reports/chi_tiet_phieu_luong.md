---
title: Chi tiết phiếu lương
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:payslip_details_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Chi tiết phiếu lương

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chi tiết phiếu lương được sử dụng để xem thông tin chi tiết về các thành phần cấu thành nên phiếu lương của nhân viên. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để kiểm tra các quy tắc lương và các khoản đóng góp. Dữ liệu được lấy từ các chứng từ Phiếu lương.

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
*   Vòng lặp qua các chứng từ được chọn để lấy thông tin nhân viên và các chi tiết liên quan.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng chi tiết theo loại danh mục quy định lương và các dòng đăng ký đóng góp.
*   Dòng con được lọc theo điều kiện hiển thị trên phiếu lương.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Chi tiết phiếu lương được trình bày với cấu trúc gồm ba phần chính:

#### Phần đầu
Phần đầu của báo cáo hiển thị thông tin chung của nhân viên và phiếu lương bao gồm các hàng tiêu đề và thông tin sau:
- Họ và tên
- Chức vụ
- Địa chỉ
- Email
- Số định danh
- Số tham chiếu
- Số tài khoản
- Ngân hàng
- Từ ngày
- Đến ngày

#### Phần thân
Phần thân báo cáo hiển thị chi tiết các khoản lương và đóng góp, được chia thành hai nhóm chính:

Nhóm Chi tiết theo loại quy tắc lương
Nhóm này hiển thị các dòng dữ liệu từ danh mục quy tắc lương. Các cột bao gồm:
- Mã
- Danh mục quy tắc lương
- Tổng cộng

Nhóm Chi tiết theo đăng ký đóng góp
Nhóm này hiển thị các dòng dữ liệu từ đăng ký đóng góp. Các cột bao gồm:
- Mã
- Tên
- Số lượng/Tỷ lệ
- Số tiền
- Tổng cộng

Các dòng dữ liệu trong phần thân được sắp xếp theo thứ tự của chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng ở phần cuối.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Code | Code | `t-esc=h['code']` | Mã của chi tiết phiếu lương. | Lấy từ trường code của chi tiết phiếu lương. | Mã của chi tiết phiếu lương (code) | [Code] |
| Salary Rule Category | Salary Rule Category | `t-esc='..'*h['level'] ; t-esc=h['rule_category']` | Danh mục quy tắc lương. | Kết hợp chuỗi ký tự của cấp độ và danh mục quy tắc lương. | Danh mục quy tắc lương (rule_category) | [Code] |
| Total | Total | `t-esc=h['total']` | Tổng cộng của chi tiết phiếu lương. | Lấy từ trường total của chi tiết phiếu lương. | Tổng cộng của chi tiết phiếu lương (total) | [Code] |
| Code | Code | `t-esc=p.get('code', '')` | Mã của dòng đăng ký đóng góp. | Lấy từ trường code của dòng đăng ký đóng góp. | Mã của dòng đăng ký đóng góp (code) | [Code] |
| Name | Name | `t-esc=p.get('name', '')` | Tên của dòng chi tiết đóng góp. | Lấy từ thuộc tính name của đối tượng p. | Tên của dòng chi tiết đóng góp (name) | [Code] |
| Quantity/rate | Quantity/rate | `t-esc=p.get('quantity', '')` | Định mức hoặc tỷ lệ của dòng chi tiết đóng góp. | Lấy từ thuộc tính quantity của đối tượng p. | Định mức hoặc tỷ lệ của dòng chi tiết đóng góp (quantity) | [Code] |
| Amount | Amount | `t-esc=p.get('amount', 0)` | Số tiền của dòng chi tiết đóng góp. | Lấy từ thuộc tính amount của đối tượng gộp với giá trị mặc định là 0. | Số tiền của dòng chi tiết đóng góp (amount) | [Code] |
| Total | Total | `t-esc=p.get('total', 0)` | Tổng cộng của dòng chi tiết đóng góp. | Lấy từ thuộc tính total của đối tượng gộp với giá trị mặc định là 0. | Tổng cộng của dòng chi tiết đóng góp (total) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Chi tiết phiếu lương hiển thị thông tin chi tiết về các thành phần cấu thành lương và các khoản đóng góp của nhân viên trong một phiếu lương cụ thể.

#### Cấu trúc báo cáo
Báo cáo bao gồm các thông tin sau:
- Code: Mã của chi tiết phiếu lương.
- Danh mục quy tắc lương: Kết hợp giữa cấp độ và danh mục quy tắc lương.
- Tổng cộng: Tổng giá trị của chi tiết phiếu lương.
- Mã của dòng đăng ký đóng góp: Mã định danh cho các dòng đóng góp.
- Tên của dòng chi tiết đóng góp: Tên mô tả của dòng đóng góp.
- Định mức hoặc tỷ lệ của dòng chi tiết đóng góp: Giá trị định mức hoặc tỷ lệ phần trăm áp dụng.
- Số tiền của dòng chi tiết đóng góp: Giá trị tiền tệ của dòng đóng góp.
- Tổng cộng của dòng chi tiết đóng góp: Tổng giá trị của dòng đóng góp.

#### Bảng cột


#### Ví dụ số liệu minh họa
Bảng sau trình bày ví dụ số liệu minh họa cho báo cáo Chi tiết phiếu lương với các dòng dữ liệu giả định:

| Code | Danh mục quy tắc lương | Tổng cộng | Code | Tên | Định mức hoặc tỷ lệ | Số tiền | Tổng cộng |
|---|---|---|---|---|---|---|---|
| CL001 | Lương cơ bản | 10,000,000 | DC01 | Bảo hiểm | 0.08 | 800,000 | 800,000 |
| CL002 | Phụ cấp | 2,000,000 | DC02 | Công đoàn | 0.01 | 100,000 | 100,000 |
| CL003 | Thưởng | 5,000,000 | DC03 | Giảm trừ | 1,000,000 | 1,000,000 | 1,000,000 |

Phép tính kiểm tra:
800,000 + 100,000 + 1,000,000 = 1,900,000 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Code lấy từ đâu?
Lấy từ trường code của chi tiết phiếu lương. Nguồn: Mã của chi tiết phiếu lương (code). Xem mục 7.

#### Cột Salary Rule Category lấy từ đâu?
Kết hợp chuỗi ký tự của cấp độ và danh mục quy tắc lương. Nguồn: Danh mục quy tắc lương. Xem mục 7.

#### Cột Total lấy từ đâu?
Lấy từ trường total của chi tiết phiếu lương. Nguồn: Tổng cộng của chi tiết phiếu lương (total). Xem mục 7.

#### Cột Code lấy từ đâu?
Lấy từ trường code của dòng đăng ký đóng góp. Nguồn: Mã của dòng đăng ký đóng góp (code). Xem mục 7.

#### Cột Name lấy từ đâu?
Lấy từ thuộc tính name của đối tượng p. Nguồn: Tên của dòng chi tiết đóng góp (name). Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-123)?
Hệ thống sử dụng quyền sudo để lấy tên đăng ký của phiếu lương, có thể làm lộ dữ liệu lương của nhân viên khác. Người dùng không có quyền xem phiếu lương của nhân viên khác bị xem được dữ liệu. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-124)?
Truy vấn SQL lấy dữ liệu phiếu lương không có điều kiện lọc theo công ty. [?]. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-123 | Hệ thống sử dụng quyền sudo để lấy tên đăng ký của phiếu lương, có thể làm lộ dữ liệu lương của nhân viên khác. | Người dùng không có quyền xem phiếu lương của nhân viên khác bị xem được dữ liệu. | Cao | [Code] |
| HT-NS-124 | Truy vấn SQL lấy dữ liệu phiếu lương không có điều kiện lọc theo công ty | [?] | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
