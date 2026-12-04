---
title: Tổng quan báo cáo
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_overview:frm_action_reports_overview
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Tổng quan báo cáo

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Tổng quan báo cáo.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Tổng quan báo cáo được sử dụng để cung cấp cái nhìn tổng thể về các báo cáo tài chính và quản trị cho người dùng hệ thống. Người dùng sử dụng báo cáo này để truy cập nhanh và quản lý danh mục báo cáo từ giao diện chính. Hệ thống lấy dữ liệu danh mục từ các mục menu của hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Tổng quan báo cáo | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Tìm kiếm | Trống | Lọc dựa trên nội dung nhập vào trường tìm kiếm trên giao diện | Chưa xác định [?] |
| Menu ứng dụng | `frm` | Hệ thống lấy danh sách menu dựa trên ngữ cảnh `application_menu` | Thay đổi danh sách menu hiển thị |
| Menu báo cáo | `frm_reports` | Hệ thống lấy danh sách menu con của `account.menu_finance_reports` loại bỏ các menu thuộc `menu_frm_reports_overview` và sắp xếp theo thứ tự | Thay đổi danh sách menu hiển thị |
| Menu tài chính | `frm` | Hệ thống lấy danh sách menu từ `account.menu_finance` và `account.menu_finance_reports`, `account.menu_finance_configuration` | Thay đổi danh sách menu hiển thị |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo Menu báo cáo và Menu tài chính: Hệ thống lấy danh sách menu con của `account.menu_finance_reports` nhưng loại bỏ các menu thuộc `menu_frm_reports_overview` khi chọn Menu báo cáo. Trong khi đó, Menu tài chính bao gồm cả `account.menu_finance`, `account.menu_finance_reports` và `account.menu_finance_configuration`. Người dùng cần xác định rõ loại menu muốn hiển thị để tránh việc thiếu hoặc thừa các mục báo cáo cần thiết.
*   Lọc theo Menu ứng dụng và Menu báo cáo: Menu ứng dụng lấy danh sách dựa trên ngữ cảnh `application_menu`, còn Menu báo cáo lọc riêng danh sách con của `account.menu_finance_reports`. Việc chọn nhầm loại menu sẽ làm thay đổi danh sách menu hiển thị trên giao diện.
*   Lọc dựa trên nội dung nhập vào trường tìm kiếm: Hệ thống lọc dựa trên nội dung nhập vào trường tìm kiếm trên giao diện. Tuy nhiên, ảnh hưởng cụ thể của việc lọc này lên dữ liệu báo cáo chưa xác định [?].

## 5. Dữ liệu nào được đưa vào
* Dữ liệu được lấy từ danh mục thực đơn hệ thống.
* Hệ thống lọc các mục thực đơn dựa trên ngữ cảnh ứng dụng (`application_menu`).
* Khi ngữ cảnh là `frm`, hệ thống lấy các thực đơn thuộc nhóm tài chính và báo cáo tài chính.
* Khi ngữ cảnh là `frm_reports`, hệ thống lấy các thực đơn con của báo cáo tài chính, loại bỏ các mục đã có trong báo cáo tổng quan và sắp xếp theo thứ tự ưu tiên.
* Các mục thực đơn không thuộc các nhóm điều kiện trên sẽ bị loại bỏ khỏi hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Tổng quan báo cáo hiển thị danh mục các báo cáo tài chính và cấu hình liên quan. Nội dung báo cáo được chia thành các nhóm dựa trên mục đích sử dụng của người dùng.

Hệ thống sắp xếp các mục báo cáo theo thứ tự ưu tiên dựa trên trường Thứ tự (`sequence`). Các mục báo cáo trùng lặp được loại bỏ để đảm bảo mỗi báo cáo chỉ xuất hiện một lần trong danh sách hiển thị.

Dòng tổng và các nhóm báo cáo được tổ chức như sau:
*   Nhóm báo cáo chính: Bao gồm các báo cáo thuộc mục Tài chính.
*   Nhóm báo cáo cụ thể: Bao gồm các báo cáo thuộc mục Báo cáo tài chính và cấu hình tài chính.

> **Lưu ý:** Khi truy cập từ giao diện báo cáo, hệ thống sẽ lọc và hiển thị các báo cáo thuộc mục Báo cáo tài chính, loại bỏ các mục đã được định nghĩa trong phần Tổng quan báo cáo để tránh trùng lặp.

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
| Kế toán → Báo cáo → Tổng quan báo cáo | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu các mục thuộc menu báo cáo tổng quan?
Khi chọn Menu báo cáo, hệ thống loại bỏ các menu thuộc menu báo cáo tổng quan.

#### Vì sao danh sách Menu tài chính khác với Menu báo cáo?
Menu tài chính bao gồm cả menu tài chính, menu báo cáo tài chính và menu cấu hình tài chính, trong khi Menu báo cáo chỉ lấy danh sách con của menu báo cáo tài chính và loại bỏ các mục tổng quan.

#### Vì sao báo cáo có thể hiển thị thiếu hoặc thừa các mục báo cáo?
Việc chọn nhầm giữa Menu ứng dụng và Menu báo cáo vì hai loại này lọc danh sách dựa trên ngữ cảnh ứng dụng hoặc danh sách con của menu báo cáo tài chính.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
