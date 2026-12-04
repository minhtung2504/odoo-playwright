---
title: In Phiếu Đề Xuất Công Tác
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_business_trip_approval:business_trip_request_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# In Phiếu Đề Xuất Công Tác

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.2.6, source đọc được 17.0.1.2.5; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để in Phiếu Đề Xuất Công Tác phục vụ việc phê duyệt và quản lý các chuyến công tác của nhân viên. Người quản lý và bộ phận hành chính sử dụng báo cáo này để kiểm tra chi tiết lịch trình, phương thức di chuyển và lưu trú của nhân viên. Dữ liệu được lấy từ các chứng từ Đề Xuất Công Tác.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: qweb-pdf (kiểu báo cáo qweb-pdf). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ Đề xuất công tác.
*   Hệ thống lấy các dòng dữ liệu từ danh sách chi tiết đề xuất công tác của chứng từ.
*   Dữ liệu hiển thị bao gồm thông tin nhân viên, phòng ban, phương thức di chuyển, phương thức lưu trú và khoảng thời gian đi công tác.
*   Dữ liệu hiển thị bao gồm thông tin phê duyệt của Giám đốc/Trưởng phòng, xác nhận chia sẻ chi phí của Trưởng phòng, thông tin soát xét và thông tin người yêu cầu.
*   Dữ liệu hiển thị bao gồm tên chứng từ, phòng ban, mô tả và địa điểm đến của đề xuất công tác.
*   Dữ liệu tại trường Địa điểm chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin chi tiết về các dòng yêu cầu trong Phiếu đề xuất công tác. Nội dung báo cáo được chia thành các nhóm thông tin sau:

Thông tin chung của phiếu
Bao gồm các thông tin định danh và mô tả chung của phiếu đề xuất:
*   Số phiếu
*   Bộ phận
*   Mô tả
*   Địa điểm
*   Địa điểm đến

Chi tiết các dòng yêu cầu
Báo cáo liệt kê danh sách các dòng yêu cầu công tác với các cột thông tin:
*   Số thứ tự
*   Nhân viên
*   Bộ phận chi trả
*   Phương thức di chuyển
*   Hình thức lưu trú
*   Thời gian đi và về

Thông tin phê duyệt và xác nhận
Phần cuối của báo cáo hiển thị các thông tin về người phê duyệt, xác nhận và yêu cầu:
*   Người phê duyệt (Giám đốc/Trưởng phòng)
*   Người xác nhận chia sẻ chi phí (Trưởng phòng bộ phận)
*   Người soát xét (Trưởng phòng bộ phận)
*   Người yêu cầu

Thứ tự sắp xếp
Dữ liệu trong báo cáo được sắp xếp theo thứ tự các dòng yêu cầu công tác thuộc phiếu đề xuất.

Dòng tổng
Chưa xác định [?] vị trí dòng tổng trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| No. | No. | `t-out=line_index + 1` | [?] | [?] | [?] | [?] |
| Employee | Employee | `t-field=line.employee_id ; t-out=line.employee_id.department_id.name` | [?] | [?] | [?] | [?] |
| Paid by department | Paid by department | `t-field=line.department_id` | [?] | [?] | [?] | [?] |
| Method | Method | `t-field=line.trip_travel_method_id` | [?] | [?] | [?] | [?] |
| Stay | Stay | `t-field=line.trip_stay_method_id` | [?] | [?] | [?] | [?] |
| Travel / Return | Travel / Return | `t-field=line.date_from ; t-field=line.date_to` | [?] | [?] | [?] | [?] |
| Approved by(Director/Chief) | Approved by(Director/Chief) | - | [?] | [?] | [?] | [?] |
| Confirm expense-sharing(Department Manager) | Confirm expense-sharing(Department Manager) | - | [?] | [?] | [?] | [?] |
| Review by(Department Manager) | Review by(Department Manager) | - | [?] | [?] | [?] | [?] |
| Requester | Requester | - | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| No. | Employee | Paid by department | Method | Stay | Travel / Return | Approved by(Director/Chief) | Confirm expense-sharing(Department Manager) | Review by(Department Manager) | Requester |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Nguyễn Văn A | Phòng Kinh doanh | Máy bay | Khách sạn | 01/01/2024 - 05/01/2024 | Giám đốc A | Quản lý B | Quản lý C | Nguyễn Văn A |
| 2 | Trần Thị B | Phòng Nhân sự | Ô tô | Nhà nghỉ | 02/01/2024 - 03/01/2024 | Giám đốc A | Quản lý D | Quản lý E | Trần Thị B |
| 3 | Lê Văn C | Phòng Kỹ thuật | Tàu hỏa | Khách sạn | 03/01/2024 - 06/01/2024 | Giám đốc B | Quản lý F | Quản lý G | Lê Văn C |

Kiểm tra phép tính:
Số dòng (3) = 1 + 1 + 1 (Số liệu minh họa)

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
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
