---
title: Bảng kê chứng từ theo tài khoản đối ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports_custom:action_print_counterpart_ledger
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê chứng từ theo tài khoản đối ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê chứng từ theo tài khoản đối ứng dùng để liệt kê và đối chiếu các chứng từ dựa trên tài khoản đối ứng. Nhân viên kế toán sử dụng báo cáo này để kiểm tra chi tiết các nghiệp vụ phát sinh liên quan đến từng tài khoản cụ thể. Hệ thống lấy số liệu từ các chứng từ kế toán đã được ghi nhận trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: qweb-pdf. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm các thông tin sau:

*   Dữ liệu lấy từ các chứng từ kế toán (`account.move`) thuộc các công ty được chọn trong bộ lọc.
*   Hệ thống lọc các chứng từ có trạng thái là "Đã ghi sổ" (`posted`).
*   Dữ liệu được lọc theo khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của chứng từ.
*   Hệ thống lọc các chứng từ có loại tài khoản thuộc loại "Tài khoản đối ứng" [?].
*   Các chứng từ không thuộc trạng thái "Đã ghi sổ" hoặc không nằm trong khoảng thời gian lựa chọn sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các chứng từ được nhóm theo tài khoản đối ứng.

Báo cáo chia thành các khối sau:
*   Nhóm tài khoản: Các chứng từ có cùng tài khoản đối ứng được nhóm lại với nhau.
*   Dòng tổng: Hiển thị tại cuối mỗi nhóm tài khoản đối ứng.

Thứ tự sắp xếp mặc định theo tài khoản đối ứng.

Chưa xác định [?] vị trí dòng tổng nằm ở đâu trong cấu trúc hiển thị cụ thể của báo cáo.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số chứng từ | Reference | `name` | Mã định danh của chứng từ | Lấy từ trường Số chứng từ của bút toán | Số của bút toán (`name`) |
| Ngày chứng từ | Date | `date` | Ngày ghi nhận nghiệp vụ | Lấy từ trường Ngày chứng từ của bút toán | Ngày của bút toán (`date`) |
| Tài khoản đối ứng | Counterpart Account | `account_id` | Tài khoản kế toán đối ứng | Lấy từ trường Tài khoản đối ứng của bút toán | Tài khoản đối ứng (`account_id`) |
| Số tiền | Amount | `amount` | Giá trị của chứng từ | Lấy từ trường Số tiền của bút toán | Số tiền của bút toán (`amount`) |

Số liệu minh họa:

| Số chứng từ | Ngày chứng từ | Tài khoản đối ứng | Số tiền |
| :--- | :--- | :--- | :--- |
| SO001 | 01/01/2024 | 1111 | 1.000.000 |
| SO002 | 01/01/2024 | 1111 | 500.000 |
| **Tổng cộng** | | | **1.500.000** |

Kiểm tra phép tính:
1.000.000 + 500.000 = 1.500.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo không có bộ lọc?
Bửa báo cáo in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
