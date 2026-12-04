---
title: Chi tiết phiếu lương theo Đăng ký đóng góp
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:action_contribution_register
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Chi tiết phiếu lương theo Đăng ký đóng góp

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Chi tiết phiếu lương theo Đăng ký đóng góp được sử dụng để liệt kê và tổng hợp danh sách các phiếu lương dựa trên dữ liệu đăng ký đóng góp trong một khoảng thời gian cụ thể. Nhân sự và bộ phận kế toán sử dụng báo cáo này để kiểm tra số lượng, đơn giá và tổng tiền đóng góp của từng phiếu lương. Dữ liệu báo cáo được lấy từ các chứng từ Đăng ký đóng góp.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ chứng từ Đăng ký đóng góp.
Hệ thống duyệt qua danh sách các Đăng ký đóng góp được chọn và lấy dữ liệu từ các phiếu lương liên quan đến từng Đăng ký đóng góp.
Dữ liệu hiển thị bao gồm các thông tin: Tên phiếu lương, Mã, Tên, Số lượng/Định mức, Số tiền và Tổng cộng.
Hệ thống tính toán và hiển thị tổng cộng cho mỗi Đăng ký đóng góp dựa trên tổng các dòng thuộc Đăng ký đóng góp đó.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Chi tiết phiếu lương theo Đăng ký đóng góp hiển thị thông tin chi tiết các phiếu lương dựa trên dữ liệu đăng ký đóng góp trong một khoảng thời gian xác định.

#### Phần đầu
Báo cáo hiển thị các thông tin chung bao gồm:
- Tên đăng ký đóng góp
- Ngày bắt đầu
- Ngày kết thúc

Bảng dữ liệu gồm 6 cột: Tên phiếu lương, Mã, Tên, Số lượng/Tỷ lệ, Số tiền, Tổng cộng.

#### Phần thân
Dữ liệu hiển thị theo thứ tự các chứng từ được chọn. Mỗi dòng trong bảng bao gồm:
- Tên phiếu lương
- Mã
- Tên
- Số lượng/Tỷ lệ
- Số tiền
- Tổng cộng

#### Phần cuối
Báo cáo hiển thị dòng Tổng cộng cho mỗi đăng ký đóng góp, hiển thị giá trị tổng của cột Tổng cộng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| PaySlip Name | PaySlip Name | `t-esc=line.slip_id.name` | Tên phiếu lương. | Lấy từ trường tên phiếu lương (slip_id.name). | Tên phiếu lương (slip_id.name) | [Code] |
| Code | Code | `t-esc=line.code` | Mã. | Lấy từ trường mã (code). | Mã (code) | [Code] |
| Name | Name | `t-esc=line.name` | Tên. | Lấy từ trường tên (name). | Tên (name) | [Code] |
| Quantity/Rate | Quantity/Rate | `t-esc=line.quantity` | Số lượng/Tỷ lệ. | Lấy từ trường số lượng/tỷ lệ (quantity). | Số lượng/Tỷ lệ (quantity) | [Code] |
| Amount | Amount | `t-esc=line.amount` | Số tiền của từng dòng phiếu lương. | Lấy giá trị từ trường amount của dòng dữ liệu. | Số tiền (line.amount) | [Code] |
| Total | Total | `t-esc=line.total` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có số dư đầu kỳ và cuối kỳ.

Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị chi tiết các dòng thành phần trong phiếu lương dựa trên thông tin đăng ký đóng góp.

#### Bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Đầu kỳ: [?]
- Dòng phát sinh: [?]
- Dòng tổng: [?]
- Cuối kỳ: [?]
- Cột hiển thị: [?]

#### Cách thức hiển thị
- Xem trực tiếp trên màn hình: Hiển thị danh sách các dòng phiếu lương với các cột thông tin cơ bản.
- In PDF: Hiển thị đầy đủ các cột thông tin, định dạng theo mẫu phiếu lương.
- Xuất Excel: Xuất dữ liệu các dòng phiếu lương ra file Excel.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo với bộ lọc mặc định:

| PaySlip Name | Code | Name | Quantity/Rate | Amount | Total |
|---|---|---|---|---|---|
| Phiếu lương tháng 10 | SL001 | Phụ cấp ăn trưa | 22 | 1,100,000 | 1,100,000 |
| Phiếu lương tháng 10 | SL001 | Lương cơ bản | 100 | 10,000,000 | 10,000,000 |
| Phiếu lương tháng 10 | SL001 | Phụ cấp điện thoại | 1 | 500,000 | 500,000 |

Kiểm tra phép tính:
1,100,000 + 10,000,000 + 500,000 = 11,600,000 (Tổng cộng)

> **Lưu ý:** Các giá trị trong cột Total hiện chưa được xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột PaySlip Name lấy từ đâu?
Lấy từ trường tên phiếu lương (slip_id.name). Nguồn: Tên phiếu lương. Xem mục 7.

#### Cột Code lấy từ đâu?
Lấy từ trường mã (code). Nguồn: Mã (code). Xem mục 7.

#### Cột Name lấy từ đâu?
Lấy từ trường tên (name). Nguồn: Tên (name). Xem mục 7.

#### Cột Quantity/Rate lấy từ đâu?
Lấy từ trường số lượng/tỷ lệ (quantity). Nguồn: Số lượng/Tỷ lệ (quantity). Xem mục 7.

#### Cột Amount lấy từ đâu?
Lấy giá trị từ trường amount của dòng dữ liệu. Nguồn: Số tiền. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo in không có số dư đầu kỳ và cuối kỳ.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo in không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
