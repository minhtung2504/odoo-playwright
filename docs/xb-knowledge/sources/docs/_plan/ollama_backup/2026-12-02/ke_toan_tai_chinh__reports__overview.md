---
title: Overview
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_overview:frm_action_overview
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Overview

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Overview.
- Ai mở được: theo quyền xem mục cha.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Tổng quan được sử dụng để cung cấp cái nhìn tổng thể về các hoạt động và dữ liệu hệ thống cho người quản trị và người dùng nghiệp vụ. Báo cáo này tổng hợp số lượng hoạt động dựa trên các hành động được định nghĩa trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Overview | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| application_menu | - | Lấy từ `self._context.get('application_menu', '')` | Nếu giá trị là `frm`, hệ thống sẽ thực thi logic lấy dữ liệu cho các chỉ số: Thu nhập hiện tại, Chi phí & Chi tiêu, Lợi nhuận trước thuế, Khoản phải thu, Khoản phải trả, Tiền mặt tại quỹ. |
| - | - | Chưa xác định [?] | - |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Lọc theo menu ứng dụng (`application_menu`) với giá trị `frm`: Hệ thống sẽ thực thi logic lấy dữ liệu cho các chỉ số: Thu nhập hiện tại, Chi phí & Chi tiêu, Lợi nhuận trước thuế, Khoản phải thu, Khoản phải trả, Tiền mặt tại quỹ. Để tránh nhầm lẫn, cần kiểm tra giá trị của biến `application_menu` trong ngữ cảnh hiện tại trước khi xem báo cáo.
*   Lọc theo các bộ lọc khác: Hệ thống chưa xác định [?] cách lọc và ảnh hưởng của các bộ lọc khác ngoài `application_menu`.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được lấy từ các loại tài khoản và các chỉ số tài chính dựa trên cấu hình hệ thống:
- Dữ liệu được lấy từ các tài khoản thuộc nhóm Thu nhập, Chi phí, Thu nhập trước thuế, Khoản phải thu, Khoản phải trả, Tiền mặt và Tiền gửi ngân hàng.
- Các dòng dữ liệu được lọc dựa trên loại tài khoản và các nhóm tài khoản được định nghĩa trong hệ thống.
- Dữ liệu được tính toán trong khoảng thời gian từ đầu tháng đến cuối tháng hiện tại và so sánh với cùng kỳ tháng trước.
- Các chỉ số như Khoản phải thu và Khoản phải trả được lọc theo trạng thái và loại tài khoản cụ thể (ví dụ: tài khoản phải thu, tài khoản phải trả).
- Các dòng dữ liệu không thuộc các loại tài khoản được cấu hình cho từng chỉ số sẽ bị loại bỏ.
- Dữ liệu hoạt động (số lượng hoạt động) được lấy từ các hoạt động liên quan đến người dùng và công ty hiện tại.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Overview hiển thị các chỉ số hoạt động và dữ liệu tổng quan của hệ thống. Báo cáo được chia thành các khối dữ liệu chính bao gồm:
*   Số lượng hoạt động: Hiển thị số lượng hoạt động dựa trên các hành động (actions) của người dùng.
*   Dữ liệu bảng điều khiển (Dashboard): Bao gồm các chỉ số tài chính như Thu nhập hiện tại (Current Income) và Chi phí & Chi tiêu (Cost & Expense).

Thứ tự sắp xếp các mục trong báo cáo được thực hiện theo danh mục menu và các chỉ số được định nghĩa trong cấu hình Dashboard. Các dòng tổng được hiển thị tại vị trí cuối của mỗi nhóm dữ liệu tương ứng.

> **Lưu ý:** Dữ liệu cho phần "Số lượng hoạt động" hiện chưa xác định [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [?]

### Xem tổng quan báo cáo

Truy cập báo cáo tại menu Kế toán → Overview.

Báo cáo này hiển thị tổng quan dữ liệu kế toán. Hiện tại, các cột hiển thị và cách tính toán cụ thể của báo cáo chưa được xác định [?].

#### Bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc dữ liệu theo khoảng thời gian chọn.
- Loại tài khoản: Lọc dữ liệu theo loại tài khoản cụ thể.
- Đối tác: Lọc dữ liệu theo đối tác liên quan.
- Trạng thái: Lọc dữ liệu theo trạng thái của bút toán.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Tổng số dư từ các bút toán trước thời điểm bắt đầu của khoảng thời gian chọn.
- Dòng phát sinh: Các bút toán phát sinh trong khoảng thời gian chọn.
- Dòng tổng: Tổng cộng các dòng phát sinh trong khoảng thời gian chọn.
- Cuối kỳ: Tổng số dư tại thời điểm kết thúc của khoảng thời gian chọn.
- Cột hiển thị: Các cột hiển thị dựa trên các điều kiện lọc đã chọn.

#### So sánh các hình thức xem
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu dạng bảng tương tác.
- In PDF: Xuất báo cáo định dạng PDF để lưu trữ hoặc gửi đi.
- Xuất Excel: Xuất dữ liệu báo cáo ra file Excel để xử lý dữ liệu.

Hiện tại, sự khác biệt giữa các hình thức xem này chưa được xác định [?].

#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| - | - | - | - | - | - |

Kiểm tra phép tính:
- [?] = [?]

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Overview | Không gắn nhóm riêng, theo quyền xem mục cha |

## 12. Hỏi đáp
#### Vì sao báo cáo hiển thị các chỉ số Thu nhập hiện tại, Chi phí & Chi tiêu, Lợi nhuận trước thuế, Khoản phải thu, Khoản phải trả, Tiền mặt tại quỹ?
Hệ thống thực thi logic lấy dữ liệu cho các chỉ số này khi bộ lọc application_menu có giá trị là frm.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
