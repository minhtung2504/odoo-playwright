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
Báo cáo Chi tiết phiếu lương được sử dụng để xem thông tin chi tiết về các thành phần cấu thành nên phiếu lương của nhân viên. Bộ phận Nhân sự và Kế toán sử dụng báo cáo này để kiểm tra các quy tắc lương và các khoản đóng góp. Dữ liệu của báo cáo được lấy từ các chứng từ Phiếu lương.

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
*   Vòng lặp qua danh sách các phiếu lương được chọn để sinh dòng cho báo cáo.
*   Dòng con thuộc danh mục chi tiết theo loại quy định lương được lọc theo điều kiện hiển thị trên phiếu lương.
*   Dòng con thuộc danh mục đăng ký đóng góp được lọc theo điều kiện hiển thị trên phiếu lương.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Chi tiết phiếu lương được trình bày với cấu trúc gồm ba phần chính:

Phần đầu
Phần này hiển thị thông tin chung của nhân viên và phiếu lương bao gồm:
- Tên: Tên nhân viên.
- Chức vụ: Chức vụ của nhân viên.
- Địa chỉ: Địa chỉ của nhân viên.
- Email: Địa chỉ email của nhân viên.
- Số định danh: Số định danh cá nhân.
- Số tham chiếu: Số của phiếu lương.
- Số tài khoản: Số tài khoản ngân hàng.
- Tên ngân hàng: Tên ngân hàng của tài khoản.
- Từ ngày: Ngày bắt đầu của phiếu lương.
- Đến ngày: Ngày kết thúc của phiếu lương.

Phần thân
Phần này hiển thị chi tiết các khoản lương và đóng góp, bao gồm 2 nhóm dữ liệu:
- Nhóm theo loại quy tắc lương: Hiển thị Mã, Loại quy tắc lương và Tổng cộng.
- Nhóm theo đăng ký đóng góp: Hiển thị Mã, Tên, Số lượng/tỷ lệ, Số tiền và Tổng cộng.

Phần cuối
Báo cáo không có dòng tổng ở phần cuối.

Thứ tự dòng
Các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Code | Code | `t-esc=h['code']` | Mã của chi tiết phiếu lương. | Lấy từ trường code của chi tiết phiếu lương. | Mã của chi tiết phiếu lương (code) | [Code] |
| Salary Rule Category | Salary Rule Category | `t-esc='..'*h['level'] ; t-esc=h['rule_category']` | Danh mục quy tắc lương. | Kết hợp chuỗi ký tự của cấp độ và danh mục quy tắc lương. | Danh mục quy tắc lương (rule_category) | [Code] |
| Total | Total | `t-esc=h['total']` | Tổng cộng của chi tiết phiếu lương. | Lấy từ trường total của chi tiết phiếu lương. | Tổng cộng của chi tiết phiếu lương (total) | [Code] |
| Code | Code | `t-esc=p.get('code', '')` | [?] | Lấy từ trường code của dòng đăng ký đóng góp. | Mã của dòng đăng ký đóng góp (code) | [Code] |
| Name | Name | `t-esc=p.get('name', '')` | Tên của dòng chi tiết đóng góp. | Lấy từ thuộc tính name của đối tượng p. | Tên của dòng chi tiết đóng góp (name) | [Code] |
| Quantity/rate | Quantity/rate | `t-esc=p.get('quantity', '')` | Định mức hoặc tỷ lệ của dòng chi tiết đóng góp. | Lấy từ thuộc tính quantity của đối tượng p. | Định mức hoặc tỷ lệ của dòng chi tiết đóng góp (quantity) | [Code] |
| Amount | Amount | `t-esc=p.get('amount', 0)` | Số tiền của dòng chi tiết đóng góp. | Lấy từ thuộc tính amount của đối tượng p. | Số tiền của dòng chi tiết đóng góp (amount) | [Code] |
| Total | Total | `t-esc=p.get('total', 0)` | Tổng cộng của dòng chi tiết đóng góp. | Lấy từ thuộc tính total của đối tượng p. | Tổng cộng của dòng chi tiết đóng góp (total) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Chi tiết phiếu lương hiển thị thông tin chi tiết về các thành phần cấu thành lương của nhân viên. Báo cáo này cho phép xem xét từng danh mục quy tắc lương và các dòng đóng góp cụ thể.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Đầu kỳ: [?]
- Dòng phát sinh: [?]
- Dòng tổng: [?]
- Cuối kỳ: [?]
- Cột hiển thị: [?]

#### Cách thức hiển thị
- Xem trực tiếp trên màn hình: Hiển thị danh sách chi tiết phiếu lương với các cột quy định.
- In PDF: Hiển thị đầy đủ các cột và dòng tổng hợp theo cấu trúc báo cáo.
- Xuất Excel: Xuất dữ liệu từ báo cáo ra file Excel với các cột tương ứng.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Code | Salary Rule Category | Total | Code | Name | Quantity/rate | Amount | Total |
|---|---|---|---|---|---|---|---|
| L01 | Cơ bản | 1000000 | D01 | Bảo hiểm | 0.08 | 80000 | 80000 |
| L02 | Phụ cấp | 500000 | D02 | Công đoàn | 0.01 | 5000 | 5000 |
| L03 | Tổng | 1500000 | D03 | Thuế | 0.05 | 75000 | 75000 |

Phép tính kiểm tra:
80000 + 5000 + 75000 = 160000 (Số liệu minh họa)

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

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Hệ thống sử dụng quyền sudo để lấy tên đăng ký của phiếu lương, có thể làm lộ dữ liệu lương của nhân viên khác. Người dùng không có quyền xem phiếu lương của nhân viên khác bị xem được dữ liệu. Xem mục 13.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Truy vấn dữ liệu phiếu lương không có điều kiện lọc theo công ty. Dữ liệu hiển thị sai lệch giữa các công ty trong cùng hệ thống. Xem mục 13.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Hệ thống sử dụng quyền sudo để lấy tên đăng ký của phiếu lương, có thể làm lộ dữ liệu lương của nhân viên khác. | Người dùng không có quyền xem phiếu lương của nhân viên khác bị xem được dữ liệu. | Cao | [Code] |
| HT-? | Truy vấn dữ liệu phiếu lương không có điều kiện lọc theo công ty | Dữ liệu hiển thị sai lệch giữa các công ty trong cùng hệ thống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
