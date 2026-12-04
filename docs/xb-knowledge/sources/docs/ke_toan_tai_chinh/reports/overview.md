---
title: Overview
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_overview:frm_action_overview
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Overview

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Overview.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Overview được sử dụng để cung cấp cái nhìn tổng quan về hoạt động và dữ liệu hệ thống cho người dùng quản trị và kế toán. Báo cáo này tổng hợp số lượng hoạt động và dữ liệu từ các thực thể liên quan trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Overview | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| application_menu | - | Lấy từ context của yêu cầu | Chưa xác định [?] |
| - | - | - | - |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Bộ lọc application_menu: Hệ thống lấy giá trị từ ngữ cảnh của yêu cầu. Do hệ thống lọc dựa trên ngữ cảnh nên kết quả hiển thị có thể thay đổi tùy vào vị trí người dùng truy cập vào báo cáo. Cần kiểm tra kỹ vị trí truy cập để đảm bảo dữ liệu hiển thị đúng mục tiêu.
*   Lọc theo application_menu: Hệ thống lọc dựa trên ngữ cảnh của yêu cầu. Chưa xác định [?] hệ quả cụ thể lên số liệu khi kết hợp với các bộ lọc khác. Để tránh nhầm lẫn, người dùng nên kiểm tra dữ liệu sau khi áp dụng bộ lọc để đảm bảo tính chính xác của báo cáo.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được lấy từ các loại chứng từ và dữ liệu sau:

*   Dữ liệu được lấy từ các loại tài khoản và các loại khoản vay dựa trên cấu hình hệ thống.
*   Dữ liệu được lọc theo loại tài khoản bao gồm: Thu nhập (Income), Chi phí (Cost & Expense), Tài sản phải thu (Asset Receivable), Tài sản ngân hàng và tiền mặt (Asset Bank, Asset Cash), Nợ phải trả (Liability Payable).
*   Dữ liệu được lọc theo khoảng thời gian từ đầu tháng đến cuối tháng hiện tại và so sánh với khoảng thời gian của tháng trước đó.
*   Dòng dữ liệu cho mục "Lợi nhuận trước thuế" (Earnings Before Tax) được tính bằng cách lấy giá trị Thu nhập trừ đi Chi phí.
*   Dòng dữ liệu cho mục "Số dư hiện tại" và "Số dư trước đó" của các mục khác được tính dựa trên các loại tài khoản tương ứng và nhân với hệ số dấu (âm hoặc dương) tùy theo quy định của từng loại.
*   Dữ liệu được lọc theo công ty của người dùng hiện tại.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Overview hiển thị các chỉ số tổng quan về hoạt động và dữ liệu tài chính. Báo cáo được chia thành các khối nội dung chính bao gồm:
*   Số lượng hoạt động: Hiển thị số lượng hoạt động chưa hoàn thành của người dùng.
*   Dữ liệu bảng điều khiển (Dashboard): Hiển thị các chỉ số tài chính như Thu nhập hiện tại, Chi phí và Chi tiêu.

Thứ tự sắp xếp các mục trong báo cáo được quy định như sau:
1.  Số lượng hoạt động: Nằm ở đầu báo cáo để người dùng nắm bắt nhanh các công việc cần xử lý.
2.  Dữ liệu Dashboard: Các chỉ số tài chính được hiển thị tiếp theo.

Các dòng tổng nằm ở vị trí cuối của mỗi nhóm dữ liệu tương ứng để tổng hợp giá trị.

> **Lưu ý:** Các chỉ số trong phần Dashboard được tính toán dựa trên các tài khoản được cấu hình trong hệ thống.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Overview | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao kết quả hiển thị của bộ lọc application_menu thay đổi?
Hệ thống lấy giá trị từ ngữ cảnh của yêu cầu nên kết quả hiển thị thay đổi tùy vào vị trí người dùng truy cập vào báo cáo.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
