---
title: Production Progress Dashboard (/my/production_progress_report)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: deliverable_payment_plan_portal:route.my.production_progress_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Production Progress Dashboard (/my/production_progress_report)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Website: Production Progress Dashboard.
- Ai mở được: theo quyền xem mục cha.
- Loại: Trang web/portal.

## 1. Báo cáo dùng để làm gì
Báo cáo Production Progress Dashboard được sử dụng để theo dõi tiến độ thực hiện các hạng mục trong dự án thi công. Người dùng thuộc bộ phận quản lý dự án và giám sát sử dụng báo cáo này để nắm bắt tình hình thực tế so với kế hoạch. Dữ liệu báo cáo được tổng hợp từ các hợp đồng, dự án và các tài khoản phân tích liên quan đến tiến độ sản xuất.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Website: Production Progress Dashboard | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng trang web. Hệ thống chưa xác định [?] khả năng xuất file PDF hoặc Excel của báo cáo này.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chưa xác định [?]
*   Chưa xác định [?]
*   Chưa xác định [?]

## 5. Dữ liệu nào được đưa vào
Dữ liệu được tổng hợp từ các thông tin sau:
- Dữ liệu lấy từ các hợp đồng và dự án có liên quan đến tiến độ sản xuất.
- Hệ thống lọc các dòng dựa trên thông tin hợp đồng, dự án và tài khoản phân tích.
- Các dòng dữ liệu được nhóm theo tài khoản phân tích để hiển thị giá trị kế hoạch, thực tế và thanh toán.
- Dữ liệu hiển thị bao gồm giá trị vượt tiến độ, giá trị chậm trễ và giá trị thực tế của hợp đồng.
- Hệ thống lấy dữ liệu từ các trường thông tin của hợp đồng và dự án để hiển thị trên bảng báo cáo.
- Các dòng không thuộc phạm vi quản lý của dự án hoặc hợp đồng hiện tại sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin tiến độ sản xuất trên trang web. Dữ liệu được tổ chức theo cấu trúc phân cấp từ Dự án đến Hợp đồng và các tài khoản kế toán liên quan.

Báo cáo chia thành các nhóm thông tin chính:
*   Thông tin hợp đồng: Hiển thị các giá trị liên quan đến hợp đồng như giá trị vượt tiến độ, giá trị chậm trễ và tỷ lệ phần trăm thực tế.
*   Giá trị thực hiện: Hiển thị giá trị thực tế của hợp đồng và giá trị IPC thực tế.
*   Giá trị còn lại: Hiển thị giá trị còn lại (WIP) và giá trị đã thanh toán.

Thứ tự sắp xếp của các cột trong bảng được quy định như sau:
1.  Nhãn cột (không xác định) [?]
2.  Tên cột
3.  Nhãn ngày tháng (hiển thị trong thẻ nhỏ)
4.  Nhãn dòng
5.  Giá trị dữ liệu

Dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo tùy thuộc vào cấu hình của bảng dữ liệu.

Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Dự án | Project | `project.display_name` | Tên dự án | Lấy từ tên hiển thị của dự án | Tên hiển thị của dự án (`project.display_name`) |
| Hợp đồng | Contract | `contract.display_name` | Tên hợp đồng | Lấy từ tên hiển thị hoặc tên của hợp đồng | Tên hiển thị của hợp đồng (`contract.display_name`) |
| Tài khoản | Account | `account.display_name` | Tên tài khoản | Lấy từ tên hiển thị của tài khoản | Tên hiển thị của tài khoản (`account.display_name`) |
| Giá trị vượt tiến độ | Ahead Value | `data['contract_info']['ahead_value']` | Giá trị vượt tiến độ | Lấy từ dữ liệu thông tin hợp đồng | Giá trị vượt tiến độ (`data['contract_info']['ahead_value']`) |
| Giá trị chậm trễ | Delayed Value | `data['contract_info']['delayed_value']` | Giá trị chậm trễ | Lấy từ dữ liệu thông tin hợp đồng | Giá trị chậm trễ (`data['contract_info']['delayed_value']`) |
| Tỷ lệ phần trăm thực tế | Actual Percent | `data['contract_info']['actual_percent']` | Tỷ lệ phần trăm thực tế | Lấy từ dữ liệu thông tin hợp đồng | Tỷ lệ phần trăm thực tế (`data['contract_info']['actual_percent']`) |
| Giá trị thực tế | Actual Value | `data['summary']['actual_vol']` | Giá trị thực tế | Lấy từ dữ liệu tổng hợp | Giá trị thực tế (`data['summary']['actual_vol']`) |
| Giá trị IPC thực tế | Actual IPC | `data['summary']['acctual_ipc']` | Giá trị IPC thực tế | Lấy từ dữ liệu tổng hợp | Giá trị IPC thực tế (`data['summary']['acctual_ipc']`) |
| Giá trị còn lại | WIP Value | `data['summary']['wip_value']` | Giá trị còn lại | Lấy từ dữ liệu tổng hợp | Giá trị còn lại (`data['summary']['wip_value']`) |
| Giá trị đã thanh toán | Actual Pay | `data['summary']['actual_pay']` | Giá trị đã thanh toán | Lấy từ dữ liệu tổng hợp | Giá trị đã thanh toán (`data['summary']['actual_pay']`) |
| Nhãn cột | Column | `data['table_columns'][0]` | Nhãn cột | Lấy từ danh sách cột của bảng | Danh sách cột (`data['table_columns'][0]`) |
| Cột | Column | `col` | Nội dung cột | Lấy từ dữ liệu cột | Nội dung cột (`col`) |
| Nhãn ngày | Date Label | `table_window['date_range_labels'][col_index]` | Nhãn ngày | Lấy từ nhãn khoảng ngày của bảng | Nhãn ngày (`table_window['date_range_labels'][col_index]`) |
| Nhãn dòng | Row Label | `row['label']` | Nhãn dòng | Lấy từ nhãn của dòng | Nhãn dòng (`row['label']`) |
| Giá trị | Value | `val` | Giá trị | Lấy từ giá trị của dòng | Giá trị (`val`) |
| Dòng 0 | Row 0 | `row[0]` | Giá trị dòng 0 | Lấy từ phần tử đầu tiên của dòng | Dòng 0 (`row[0]`) |
| Giá trị | Value | `val` | Giá trị | Lấy từ giá trị của dòng | Giá trị (`val`) |

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

> **Lưu ý:** Hiện tại chưa xác định các cột cụ thể của báo cáo vì không có cột khai báo tĩnh [?]. Cần mở mẫu báo cáo để đối chiếu các cột do template hoặc mẫu in sinh ra. |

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
