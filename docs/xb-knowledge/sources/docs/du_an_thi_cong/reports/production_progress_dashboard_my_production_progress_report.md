---
title: Production Progress Dashboard (/my/production_progress_report)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: deliverable_payment_plan_portal:route.my.production_progress_report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Production Progress Dashboard (/my/production_progress_report)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Website: Production Progress Dashboard.
- Ai mở được: theo quyền xem mục cha.
- Loại: Trang web/portal.

## 1. Báo cáo dùng để làm gì
Báo cáo Production Progress Dashboard được sử dụng để theo dõi tiến độ thực hiện các hạng mục trong dự án thi công. Người dùng sử dụng báo cáo này để quản lý khối lượng công việc đã hoàn thành so với kế hoạch và kiểm soát các khoản thanh toán liên quan. Dữ liệu báo cáo được tổng hợp từ các hợp đồng, dự án và tài khoản phân tích liên quan đến tiến độ sản xuất.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Website: Production Progress Dashboard | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng trang web và hỗ trợ xem trực tiếp trên trình duyệt. Hệ thống chưa xác định khả năng xuất file PDF hoặc Excel [?].

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chưa xác định [?]
*   Chưa xác định [?]
*   Chưa xác định [?]
*   Chưa xác định [?]

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bản ghi thuộc loại Dự án và Hợp đồng trong hệ thống.
*   Hệ thống lọc các bản ghi dựa trên thông tin Dự án, Hợp đồng và Tài khoản phân tích.
*   Dữ liệu hiển thị bao gồm các thông tin về khối lượng kế hoạch, khối lượng thực tế và giá trị thanh toán.
*   Các dòng dữ liệu được lọc theo phạm vi ngày và các thông tin định danh của hợp đồng.
*   Dữ liệu được nhóm theo các cột thông tin bao gồm: tên dự án, tên hợp đồng, tên tài khoản phân tích và các chỉ số tiến độ.
*   Các dòng không thuộc phạm vi chọn lọc của hợp đồng hoặc không có dữ liệu liên quan đến tiến độ sản xuất sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin tiến độ sản xuất trên trang web. Dữ liệu được trình bày theo cấu trúc bảng với các nhóm thông tin chính bao gồm:

Thông tin hợp đồng
Nhóm này hiển thị các thông tin cơ bản của hợp đồng bao gồm:
- Tên dự án
- Tên hợp đồng
- Tài khoản kế toán

Thông tin khối lượng và tiến độ
Nhóm này hiển thị các giá trị định lượng và tỷ lệ phần trăm:
- Khối lượng kế hoạch
- Giá trị vượt kế hoạch
- Giá trị chậm trễ
- Khối lượng thực tế
- Tỷ lệ phần trăm thực tế
- Giá trị IPC thực tế
- Giá trị còn lại (WIP)
- Giá trị đã thanh toán

Báo cáo sắp xếp dữ liệu theo thứ tự các cột được định nghĩa trong cấu hình bảng. Các dòng tổng nằm ở cuối báo cáo để tổng hợp dữ liệu của các nhóm trên.

Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Dự án | Project | `project.display_name` | Tên dự án | Lấy từ tên hiển thị của dự án | Tên hiển thị của dự án (`project.display_name`) |
| Hợp đồng | Contract | `contract.display_name` | Tên hợp đồng | Lấy từ tên hiển thị hoặc tên của hợp đồng | Tên hiển thị của hợp đồng (`contract.display_name`) |
| Tài khoản | Account | `account.display_name` | Tài khoản kế toán | Lấy từ tên hiển thị của tài khoản | Tên hiển thị của tài khoản (`account.display_name`) |
| Khối lượng kế hoạch | Plan Volume | `data['summary']['plan_vol']` | Khối lượng kế hoạch | Lấy từ dữ liệu tổng hợp | Giá trị khối lượng kế hoạch (`data['summary']['plan_vol']`) |
| Giá trị vượt kế hoạch | Ahead Value | `data['contract_info']['ahead_value']` | Giá trị vượt kế hoạch | Lấy từ dữ liệu thông tin hợp đồng | Giá trị vượt kế hoạch (`data['contract_info']['ahead_value']`) |
| Giá trị chậm trễ | Delayed Value | `data['contract_info']['delayed_value']` | Giá trị chậm trễ | Lấy từ dữ liệu thông tin hợp đồng | Giá trị chậm trễ (`data['contract_info']['delayed_value']`) |
| Khối lượng thực tế | Actual Volume | `data['summary']['actual_vol']` | Khối lượng thực tế | Lấy từ dữ liệu tổng hợp | Giá trị khối lượng thực tế (`data['summary']['actual_vol']`) |
| Tỷ lệ phần trăm thực tế | Actual Percent | `data['contract_info']['actual_percent']` | Tỷ lệ phần trăm thực tế | Lấy từ dữ liệu thông tin hợp đồng | Tỷ lệ phần trăm thực tế (`data['contract_info']['actual_percent']`) |
| Giá trị IPC thực tế | Actual IPC | `data['summary']['acctual_ipc']` | Giá trị IPC thực tế | Lấy từ dữ liệu tổng hợp | Giá trị IPC thực tế (`data['summary']['acctual_ipc']`) |
| Giá trị còn lại (WIP) | WIP Value | `data['summary']['wip_value']` | Giá trị còn lại | Lấy từ dữ liệu tổng hợp | Giá trị còn lại (`data['summary']['wip_value']`) |
| Giá trị đã thanh toán | Actual Pay | `data['summary']['actual_pay']` | Giá trị đã thanh toán | Lấy từ dữ liệu tổng hợp | Giá trị đã thanh toán (`data['summary']['actual_pay']`) |
| Nhãn cột | Column Label | `col` | Nhãn cột | Lấy từ cấu hình cột của bảng | Nhãn cột (`col`) |
| Giá trị | Value | `val` | Giá trị của ô | Lấy từ giá trị của dòng | Giá trị (`val`) |
| Nhãn dòng | Row Label | `row['label']` | Nhãn dòng | Lấy từ nhãn của dòng | Nhãn dòng (`row['label']`) |
| Giá trị dòng | Row Value | `row[0]` | Giá trị của dòng | Lấy từ giá trị đầu tiên của dòng | Giá trị dòng (`row[0]`) |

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
| Website: Production Progress Dashboard | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
