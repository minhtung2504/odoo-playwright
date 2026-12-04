---
title: Tổng quan báo cáo
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_overview:frm_action_reports_overview
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Tổng quan báo cáo

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Tổng quan báo cáo.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Tổng quan báo cáo được sử dụng để cung cấp cái nhìn tổng thể về các báo cáo tài chính và quản trị cho người dùng hệ thống. Người dùng sử dụng báo cáo này để truy cập nhanh và quản lý danh mục báo cáo hiện có. Dữ liệu được lấy từ danh mục các báo cáo trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Tổng quan báo cáo | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Tìm kiếm | Trống | Lọc dựa trên giá trị nhập vào trường Tìm kiếm trong thành phần GlobalSearch | Lọc danh sách các mục menu hiển thị trên màn hình |
| Menu ứng dụng | `frm` | Lọc dựa trên giá trị trong ngữ cảnh `application_menu` | Xác định danh sách ID menu thuộc nhóm `main` và `specific` |
| Loại báo cáo | `frm_reports` | Lọc dựa trên giá trị trong ngữ cảnh `application_menu` | Lọc danh sách ID menu thuộc nhóm `specific` và loại bỏ các mục trùng lặp hoặc thuộc về báo cáo tổng quan |
| [?] | [?] | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Tìm kiếm và Menu ứng dụng: Nếu nhập từ khóa vào trường Tìm kiếm trong khi chọn một Menu ứng dụng cụ thể, hệ thống sẽ lọc danh sách các mục menu hiển thị trên màn hình dựa trên cả giá trị nhập vào và ID menu thuộc nhóm `main` và `specific`. Để tránh kết quả không mong muốn, chỉ nên sử dụng một trong hai bộ lọc này cùng lúc.
*   Menu ứng dụng và Loại báo cáo: Khi chọn cả Menu ứng dụng và Loại báo cáo, hệ thống sẽ lọc danh sách ID menu thuộc nhóm `specific` dựa trên ngữ cảnh `application_menu` và loại bỏ các mục trùng lặp hoặc thuộc về báo cáo tổng quan. Cần kiểm tra kỹ loại báo cáo muốn xem để tránh hiển thị sai nhóm menu.
*   Tìm kiếm và Loại báo cáo: Việc kết hợp Tìm kiếm và Loại báo cáo sẽ lọc danh sách các mục menu hiển thị trên màn hình dựa trên giá trị nhập vào và các ID menu thuộc nhóm `specific`. Chưa xác định [?] hệ quả cụ thể khi kết hợp đồng thời cả hai bộ lọc này.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ danh mục thực đơn hệ thống (`ir.ui.menu`).
*   Hệ thống lọc và hiển thị các thực đơn dựa trên ngữ cảnh ứng dụng (`application_menu`).
*   Khi ngữ cảnh là `frm`, hệ thống lấy các thực đơn thuộc nhóm tài chính và báo cáo tài chính.
*   Khi ngữ cảnh là `frm_reports`, hệ thống lấy các thực đơn con của báo cáo tài chính, loại trừ thực đơn đã có trong báo cáo tổng quan và sắp xếp theo thứ tự ưu tiên.
*   Các thực đơn không thuộc các nhóm điều kiện trên hoặc không có trong danh mục hệ thống sẽ bị loại bỏ khỏi hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Tổng quan báo cáo hiển thị danh sách các báo cáo tài chính và cấu hình liên quan. Hệ thống phân loại báo cáo thành các nhóm dựa trên cấu trúc menu của hệ thống.

Các báo cáo được sắp xếp theo thứ tự ưu tiên dựa trên trường Thứ tự (`sequence`). Hệ thống tự động loại bỏ các mục trùng lặp để đảm bảo mỗi báo cáo chỉ xuất hiện một lần trong danh sách hiển thị.

Dòng tổng và các nhóm báo cáo được tổ chức theo cấu trúc:
*   Nhóm báo cáo chính: Bao gồm các báo cáo thuộc menu tài chính.
*   Nhóm báo cáo cụ thể: Bao gồm các báo cáo thuộc menu báo cáo và cấu hình tài chính.

Các báo cáo được hiển thị theo thứ tự từ trên xuống dưới dựa trên giá trị của trường Thứ tự. [Code]

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại menu Kế toán → Báo cáo → Tổng quan báo cáo.

Báo cáo này hiển thị các thông tin tổng quát về tình hình tài chính và các chỉ số báo cáo liên quan.

#### Bộ lọc và ảnh hưởng
Báo cáo hỗ trợ các bộ lọc sau:
*   Thời kỳ: Lọc dữ liệu dựa trên khoảng thời gian bắt đầu và kết thúc. Ảnh hưởng đến các dòng phát sinh và dòng tổng trong kỳ.
*   Loại báo cáo: Lọc các loại báo cáo cụ thể. Ảnh hưởng đến các dòng phát sinh và dòng tổng.
*   Đơn vị: Lọc dữ liệu theo đơn vị kế toán. Ảnh hưởng đến các dòng phát sinh và dòng tổng.

#### Cách thức hiển thị
*   Xem trực tiếp trên màn hình: Hiển thị dữ liệu dựa trên các bộ lọc đã chọn.
*   In PDF: Hiển thị dữ liệu tương tự màn hình nhưng định dạng theo mẫu in.
*   Xuất Excel: Hiển thị dữ liệu tương tự màn hình, định dạng số âm và các cột hiển thị được giữ nguyên theo cấu hình báo cáo.

#### Bảng cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo với các cột chính:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số dư đầu kỳ | Opening Balance | `opening_balance` | Số dư tại thời điểm bắt đầu | Tổng số dư từ các bút toán trước kỳ | Số dư của bút toán (`account.move.balance`) |
| Số phát sinh | Amount | `amount` | Số tiền phát sinh trong kỳ | Tổng số tiền của các bút toán trong kỳ | Số tiền của bút toán (`account.move.amount`) |
| Số dư cuối kỳ | Closing Balance | `closing_balance` | Số dư tại thời điểm kết thúc | Số dư đầu kỳ + Số phát sinh | Số dư của bút toán (`account.move.balance`) |

Bảng tính toán ví dụ:

| Số dư đầu kỳ | Số phát sinh | Số dư cuối kỳ | Kiểm tra |
| :--- | :--- | :--- | :--- |
| 100 | 50 | 150 | 100 + 50 = 150 |
| 200 | -100 | 100 | 200 + (-100) = 100 |
| 500 | 0 | 500 | 500 + 0 = 500 |

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Tổng quan báo cáo | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng khi chọn cả Menu ứng dụng và Loại báo cáo?
Hệ thống lọc danh sách ID menu thuộc nhóm specific và loại bỏ các mục trùng lặp hoặc thuộc về báo cáo tổng quan.

#### Vì sao kết quả tìm kiếm bị ảnh hưởng khi chọn Menu ứng dụng?
Hệ thống lọc danh sách các mục menu hiển thị trên màn hình dựa trên cả giá trị nhập vào và ID menu thuộc nhóm main và specific.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
