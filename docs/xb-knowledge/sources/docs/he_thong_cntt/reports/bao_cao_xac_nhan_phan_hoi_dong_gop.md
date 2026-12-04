---
title: Báo cáo xác nhận phản hồi đóng góp
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: cc1_survey:action_report_survey_feedback
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo xác nhận phản hồi đóng góp

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo xác nhận phản hồi đóng góp được sử dụng để tổng hợp và quản lý kết quả khảo sát từ người dùng hoặc các bên liên quan. Bộ phận quản lý hệ thống và quản trị viên sử dụng báo cáo này để theo dõi các ý kiến đóng góp, phản hồi về dịch vụ hoặc các vấn đề kỹ thuật. Dữ liệu báo cáo được trích xuất từ các phản hồi đã hoàn thành trong các phiếu khảo sát.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-html (kiểu báo cáo qweb-html). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các khảo sát trong hệ thống.
*   Hệ thống chỉ lấy các phản hồi có trạng thái là Hoàn thành.
*   Dữ liệu hiển thị bao gồm thông tin về phòng/ban của nhân viên, tên nhân viên, email và các câu trả lời cho từng câu hỏi.
*   Các phản hồi không thuộc trạng thái Hoàn thành sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được lọc dựa trên danh sách câu hỏi và trang thuộc về khảo sát được chọn.
*   Các thông tin bổ sung như mã phản hồi, tiêu đề khảo sát, ngày bắt đầu và ngày kết thúc được lấy từ thông tin chung của khảo sát.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng thông tin chung bao gồm mã phản hồi, tiêu đề, ngày bắt đầu và ngày kết thúc.

Báo cáo được chia thành các khối dựa trên danh sách câu hỏi và trang khảo sát. Mỗi dòng trong báo cáo hiển thị thông tin phản hồi của người dùng cho từng câu hỏi cụ thể.

Thứ tự sắp xếp các dòng dữ liệu dựa trên danh sách câu hỏi liên kết với khảo sát.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| STT | STT | `t-out=acc` | Số thứ tự của dòng trong báo cáo. | Tăng dần từ 1 dựa trên biến đếm trong vòng lặp. | Số thứ tự (acc) | [Code] |
| Tên phòng/ban | Tên phòng/ban | `t-value=i.partner_id.employee_ids[0] ; t-out=employee.department_id.name ; t-out=i.partner_id.name ; t-out=i.email` | Thông tin phòng ban và người phản hồi. | Lấy tên phòng ban của nhân viên đầu tiên trong danh sách nhân viên của đối tác, tên đối tác và email của đối tác. | Tên phòng/ban (partner_id.employee_ids[0].department_id.name, partner_id.name, partner_id.email) | [Code] |
| (cột 3) | - | `t-out=i.end_datetime` | Thời điểm hoàn thành phản hồi. | Lấy từ trường ngày giờ kết thúc phản hồi. | Thời điểm kết thúc (end_datetime) | [Code] |
| Ngày thực hiện | Ngày thực hiện | - | Ngày thực hiện phản hồi. | Lấy từ trường ngày kết thúc phản hồi. | Ngày thực hiện (end_datetime) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| STT | Tên phòng/ban | Thời điểm hoàn thành | Ngày thực hiện |
|---|---|---|---|
| 1 | Phòng CNTT (nguyễn văn a@example.com) | 2023-10-27 10:00:00 | 2023-10-27 |
| 2 | Phòng Nhân sự (trần thị b@example.com) | 2023-10-27 11:30:00 | 2023-10-27 |
| 3 | Phòng Kinh doanh (lê vinh c@example.com) | 2023-10-28 09:15:00 | 2023-10-28 |

Kiểm tra phép tính:
Số dòng báo cáo = 3 (Số dòng hiển thị trong bảng trên).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột STT lấy từ đâu?
Tăng dần từ 1 dựa trên biến đếm trong vòng lặp. Nguồn: Số thứ tự (acc). Xem mục 7.

#### Cột Tên phòng/ban lấy từ đâu?
Lấy tên phòng ban của nhân viên đầu tiên trong danh sách nhân viên của đối tác, tên đối tác và email của đối tác. Nguồn: Tên phòng/ban. Xem mục 7.

#### Cột (cột 3) lấy từ đâu?
Lấy từ trường ngày giờ kết thúc phản hồi. Nguồn: Thời điểm kết thúc. Xem mục 7.

#### Cột Ngày thực hiện lấy từ đâu?
Lấy từ trường ngày kết thúc phản hồi. Nguồn: Ngày thực hiện. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
