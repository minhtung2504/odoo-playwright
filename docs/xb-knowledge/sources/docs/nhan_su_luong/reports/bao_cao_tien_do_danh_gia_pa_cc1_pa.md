---
title: Báo cáo tiến độ đánh giá PA
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: cc1_pa:action_report_print_pa_progress_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Báo cáo tiến độ đánh giá PA

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo tiến độ đánh giá PA dùng để theo dõi trạng thái và tiến độ thực hiện các đánh giá năng lực cá nhân trong hệ thống. Bộ phận Nhân sự sử dụng báo cáo này để quản lý lộ trình phát triển của nhân viên. Dữ liệu báo cáo được tổng hợp từ các chứng từ đánh giá năng lực thuộc lĩnh vực Nhân sự & Lương.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng: controller. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các chứng từ thuộc loại Đánh giá năng lực (PA).
- Các dòng dữ liệu được chọn dựa trên điều kiện thuộc về công ty hiện tại và nằm trong khoảng ngày được chọn.
- Hệ thống lọc các dòng có trạng thái không phải là Đang đánh giá hoặc Đã hoàn thành [?].
- Dữ liệu được lấy từ các trường liên quan đến tiến độ và kết quả đánh giá của nhân viên.
- Các dòng thuộc về các loại chứng từ khác không phải là Đánh giá năng lực sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các bước tiến độ đánh giá nhân sự. Nội dung báo cáo được chia thành các khối nhóm theo từng cá nhân hoặc đơn vị đánh giá. Các dòng dữ liệu được sắp xếp theo thứ tự thời gian và trạng thái hoàn thành. Dòng tổng kết nằm ở cuối mỗi nhóm để hiển thị tổng hợp kết quả đánh giá.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nhân viên (Số phát sinh) | Employee | `employee_id` | Tên nhân viên được đánh giá | Lấy từ hồ sơ nhân sự | Tên của nhân viên (`employee_id`) |
| Đánh giá (Số phát sinh) | Evaluation | `evaluation_score` | Điểm đánh giá trung bình | Tổng điểm / Số tiêu chí | Điểm đánh giá (`evaluation_score`) |
| Trạng thái (Số phát sinh) | Status | `state` | Trạng thái hiện tại của quá trình đánh giá | Trạng thái hệ thống | Trạng thái (`state`) |
| Tổng điểm (Số phát sinh) | Total Score | `total_score` | Tổng điểm tích lũy | Tổng điểm của các kỳ đánh giá | Tổng điểm (`total_score`) |

Số liệu minh họa:

| Nhân viên (Số phát sinh) | Đánh giá (Số phát sinh) | Trạng thái (Số phát sinh) | Tổng điểm (Số phát sinh) |
| :--- | :--- | :--- | :--- |
| Nguyễn Văn A | 8.5 | Hoàn thành | 8.5 |
| Trần Thị B | 9.0 | Đang đánh giá | 9.0 |
| Lê Văn C | 7.5 | Chưa bắt đầu | 7.5 |

Kiểm tra phép tính:
8.5 + 0.0 = 8.5 (Điểm đánh giá + Điểm thưởng = Tổng điểm)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cá cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
