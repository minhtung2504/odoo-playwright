---
title: BM.01TT - Báo cáo đề nghị tạm ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_approval_report:advance_request_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# BM.01TT - Báo cáo đề nghị tạm ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo đề nghị tạm ứng được sử dụng để tổng hợp và trình duyệt các yêu cầu tạm ứng của nhân viên. Bộ phận nhân sự hoặc kế toán sử dụng báo cáo này để kiểm soát danh sách các khoản tạm ứng đang chờ phê duyệt hoặc đã được phê duyệt. Dữ liệu báo cáo được lấy từ các chứng từ đề nghị tạm ứng trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo đề nghị tạm ứng được in từ chứng từ đề nghị tạm ứng.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách dòng của chứng từ đó.
Dòng con được hiển thị dựa trên điều kiện `not o._report_get_analytic_account_name(check_in_line=True) and line.analytic_distribution and line_analytic_name`.
Các dòng con được lọc dựa trên điều kiện `cash_receiver` để hiển thị thông tin người nhận tiền.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề hiển thị thông tin chung của chứng từ bao gồm:
- Tên công ty (viết hoa)
- Chế độ thanh toán
- Tên nhân viên
- Tên công việc của nhân viên
- Tên phòng ban
- Số tiền
- Nhãn
- Tên tài khoản phân tích
- Ngày đến hạn tối thiểu

#### Phần thân
Báo cáo hiển thị danh sách các dòng chi tiết dựa trên thứ tự chứng từ được chọn. Mỗi dòng bao gồm các thông tin:
- Số thứ tự
- Ngày chứng từ
- Số chứng từ
- Diễn giải
- Số tiền

Các dòng này được lặp qua danh sách dòng của chứng từ.

#### Phần cuối
Báo cáo hiển thị dòng tổng cộng bao gồm:
- Nhãn "Tổng cộng"
- Số tiền tổng cộng

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `t-out=stt` | Số thứ tự của dòng trong báo cáo. | Lấy giá trị từ biến stt. | Số thứ tự (stt) | [Code] |
| Ngày chứng từ | Ngày chứng từ | - | [?] | [?] | [?] | [?] |
| Số chứng từ | Số chứng từ | - | [?] | [?] | [?] | [?] |
| Diễn giải | Diễn giải | `t-field=line.name ; t-value=o._report_get_analytic_account_name(line.id) ; t-out=line_analytic_name` | [?] | [?] | [?] | [?] |
| Số tiền | Số tiền | `t-field=line.amount` | Số tiền của từng dòng chi tiết. | Lấy từ trường amount của dòng chi tiết. | Số tiền (line.amount) | [Code] |
| STT | STT | `t-out=stt` | [?] | [?] | [?] | [?] |
| Ngày chứng từ | Ngày chứng từ | - | [?] | [?] | [?] | [?] |
| Số chứng từ | Số chứng từ | - | [?] | [?] | [?] | [?] |
| Diễn giải | Diễn giải | `t-field=line.name ; t-value=o._report_get_analytic_account_name(line.id) ; t-out=line_analytic_name` | Cho biết nội dung diễn giải của từng dòng trong đề nghị tạm ứng. | Lấy giá trị từ hàm _report_get_analytic_account_name dựa trên ID của dòng. | Diễn giải (line.name) | [Code] |
| Số tiền | Số tiền | `t-field=line.amount` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có số dư đầu kỳ và cuối kỳ.

Báo cáo in có dòng tổng. Dòng tổng này hiển thị giá trị của trường Số tiền (`o.amount`) và được đặt trong hàng có nhãn Tổng cộng.

## 9. Ví dụ
| STT | Ngày chứng từ | Số chứng từ | Diễn giải | Số tiền |
|---|---|---|---|---|
| 1 | 01/01/2024 | ADV/001 | Chi phí tiếp khách | 1,000,000 |
| 2 | 01/01/2024 | ADV/001 | Chi phí văn phòng phẩm | 500,000 |
| 3 | 02/01/2024 | ADV/002 | Chi phí vận chuyển | 200,000 |

Kiểm tra phép tính:
1,000,000 + 500,000 = 1,500,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Lấy giá trị từ biến stt. Nguồn: Số thứ tự (stt). Xem mục 7.

#### Cột Số tiền lấy từ đâu?
Lấy từ trường amount của dòng chi tiết. Nguồn: Số tiền. Xem mục 7.

#### Cột Diễn giải lấy từ đâu?
Lấy giá trị từ hàm _report_get_analytic_account_name dựa trên ID của dòng. Nguồn: Diễn giải. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo in không có số dư đầu kỳ và cuối kỳ.

#### Vì sao báo cáo có dòng Tổng cộng?
Báo cáo in có dòng Tổng cộng hiển thị giá trị của trường Số tiền.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
